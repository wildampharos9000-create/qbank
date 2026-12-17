---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Basic Occupational Safety and Health
topic: "Process Safety Management (PSM), HAZOP, and Dust-Vapor Explosion Prevention (optional)"
subtopic:
  - "Process Safety Management (PSM) and Inherently Safer Design (ISD)"
  - "Hazard and Operability Study (HAZOP), LOPA, and SIL Allocation"
  - "Flammable Vapor-Air Explosions, Flammability Diagrams, and Inerting"
  - "Combustible Dust Explosions, Kst Classification, and Dust Hazard Analysis"
  - "Explosion Venting, Suppression, Isolation, and Hazardous Area Classification"
concepts:
  - Personal occupational safety vs. process safety and Loss of Primary Containment (LOPC)
  - OSHA 29 CFR 1910.119 14 PSM elements, Appendix A threshold quantities, and recurring audit/revalidation intervals
  - CCPS Risk-Based Process Safety (RBPS), Inherently Safer Design (ISD), Swiss Cheese model, and Independent Protection Layers (IPL)
  - IEC 61882 HAZOP guide words, parameters, deviations, study nodes, and structured worksheets
  - Layer of Protection Analysis (LOPA) and IEC 61511 Safety Integrity Level (SIL 1 to SIL 4) PFD/RRF allocation
  - Vapor flammability limits (LFL, UFL), flash point, AIT, LOC, Le Chatelier mixing rule, and Burgess-Wheeler temperature scaling
  - Ternary flammability diagrams (Fuel-O2-N2), NFPA 69 LOC safety margins, and Crowl & Louvar pressure, vacuum, and sweep purging
  - Dust Explosion Pentagon, primary vs. secondary explosions, 0.8 mm fugitive dust threshold, and hybrid mixtures
  - ASTM E1226 20-L sphere testing, cube-root law, Kst deflagration index, St 0 to St 3 hazard classes, and NFPA 660 DHA
  - Deflagration vs. detonation, DDT, BLEVE, NFPA 68 dust deflagration venting, and NFPA 69 suppression and isolation
  - NEC Article 500 Class/Division vs. IEC 60079 Zone 0/1/2 and 20/21/22, temperature classes T1 to T6, and NFPA 77 static electricity control
needs:
  - "[[Fire protection & industrial safety]]"
  - "[[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]]"
sources:
  - "OSHA 29 CFR 1910.119 (Process Safety Management of Highly Hazardous Chemicals, including Appendix A)"
  - "CCPS, Guidelines for Risk Based Process Safety (2007) and Layer of Protection Analysis (LOPA, 2001)"
  - "IEC 61882:2016 (Hazard and Operability Studies, HAZOP Application Guide) and IEC 61511 / IEC 61508 (Functional Safety, SIL)"
  - "Crowl, D. A., & Louvar, J. F., Chemical Process Safety: Fundamentals with Applications (4th ed., Pearson)"
  - "NFPA 68 (Standard on Explosion Protection by Deflagration Venting), NFPA 69 (Standard on Explosion Prevention Systems), NFPA 77 (Recommended Practice on Static Electricity), and NFPA 660 (Standard for Combustible Dusts, 2025 ed.)"
  - "Eckhoff, R. K., Dust Explosions in the Process Industries (3rd ed., Gulf Professional Publishing)"
  - "NFPA 70 (National Electrical Code, Articles 500, 505, 506) and IEC 60079 Series (Explosive Atmospheres)"
  - "Philippine DOLE Occupational Safety and Health Standards (OSHS), RA 11058, and RA 9514 (Revised Fire Code of the Philippines)"
status: unread
board-subject: MESL
semester: 4th Year - 2nd Semester
tags:
  - bosh
  - process-safety
  - psm
  - hazop
  - lopa
  - dust-explosion
  - vapor-explosion
  - mesl
  - optional
---

# Process Safety Management (PSM), HAZOP, and Dust-Vapor Explosion Prevention (optional)

> [!abstract] Overview
> - **Section 1** separates occupational injury prevention from catastrophic Loss of Primary Containment (LOPC), covering OSHA 29 CFR 1910.119 (14 PSM elements and Appendix A threshold quantities), CCPS Risk-Based Process Safety, Inherently Safer Design (ISD), and the Independent Protection Layer (IPL) architecture.
> - **Section 2** builds the IEC 61882 HAZOP method node by node on a mechanical refrigeration receiver, then connects qualitative HAZOP findings to semi-quantitative Layer of Protection Analysis (LOPA) and IEC 61511 Safety Integrity Level (SIL) allocation.
> - **Section 3** extends fire science from [[Fire protection & industrial safety]] into quantitative vapor flammability: Le Chatelier's mixing rule, temperature effects, ternary Fuel-$\text{O}_2$-$\text{N}_2$ flammability diagrams, NFPA 69 Limiting Oxygen Concentration (LOC) margins, and nitrogen purging equations.
> - **Section 4** develops combustible dust explosion physics: the Dust Explosion Pentagon, primary-to-secondary dust cascades, ASTM E1226 20-L sphere testing, the cube-root law ($K_{\text{st}}$), St hazard classes, hybrid mixtures, and Dust Hazard Analysis (DHA) under NFPA 660.
> - **Section 5** contrasts deflagration, detonation, and BLEVE mechanics, then applies NFPA 68 deflagration vent sizing and NFPA 69 suppression and mechanical isolation to industrial dust collectors and process vessels.
> - **Section 6** links electrical safety from [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]] to hazardous area classification (NEC Class/Division vs. IEC 60079 Zones, temperature classes T1 to T6) and NFPA 77 static electricity control.
> - **Section 7 and Appendices A to C** provide seven folded self-checks, a four-pattern Board-Exam Solving Guide, a grouped formula sheet, twelve exam traps, and a full source and figure manifest.

**Sources.** OSHA 29 CFR 1910.119 (PSM and Appendix A); CCPS *Guidelines for Risk Based Process Safety* and *Layer of Protection Analysis*; IEC 61882 (HAZOP); IEC 61511 / IEC 61508 (Functional Safety); Crowl & Louvar *Chemical Process Safety* (4th ed.); NFPA 68, NFPA 69, NFPA 77, and NFPA 660 (2025 ed.); Eckhoff *Dust Explosions in the Process Industries*; NEC Articles 500/505/506 and IEC 60079; Philippine DOLE OSHS, RA 11058, and RA 9514.

**How to read this pack.** Sections 1, 2.1, 4.1, and 6.1 are conceptual and regulatory foundations; Sections 2.3, 3.2 to 3.4, 4.2, 5.2, and 6.2 carry the calculation methods tested in industrial plant safety and process engineering exams. Work through the six numbered examples with a calculator before attempting Section 7.

**Assumed background.** Basic combustion chemistry and the fire tetrahedron from [[Fire protection & industrial safety]], plus Permit-to-Work (PTW), Lockout/Tagout (LOTO), electrical shock basics, and confined-space LEL/$\text{O}_2$ atmospheric limits from [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]].

---

## 1. Process safety management (PSM) and inherently safer design (ISD)

A plant can run for five years with zero lost-time injuries from slips, cuts, or unguarded shafts and still suffer a fatal vapor-cloud explosion on a single shift. Occupational safety (the focus of [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]]) protects individual workers from high-frequency, localized mechanical and electrical hazards. **Process safety** prevents **Loss of Primary Containment (LOPC)**: the unplanned release of pressurized, toxic, flammable, or reactive inventory from pipes, vessels, heat exchangers, or storage tanks. Because a single rupture releases megajoules of stored chemical or thermal energy across an entire site, personal injury rates (such as TRIR) do not measure process safety health *(CCPS RBPS, Ch. 1, pp. 1–18; Crowl & Louvar 4e, Ch. 1, pp. 1–22)*.

Four historical disasters shaped modern process safety standards:
1. **Bhopal, India (1984):** Water ingress into a methyl isocyanate (MIC) storage tank triggered a runaway exothermic reaction while the refrigeration chiller, flare tower, and caustic scrubber were out of service; toxic vapor spread over the surrounding city.
2. **Piper Alpha, North Sea (1988):** A breakdown in Permit-to-Work (PTW) handover caused operators to start a condensate pump whose pressure safety valve had been removed and replaced with a hand-tight blind flange; the leak caused cascading hydrocarbon fires.
3. **BP Texas City Refinery, USA (2005):** Overfilling a raffinate splitter tower during startup sent liquid hydrocarbons out an atmospheric blowdown stack instead of a closed flare; the resulting vapor cloud ignited from a running truck engine near temporary trailers.
4. **Imperial Sugar, Georgia, USA (2008):** Enclosing a steel conveyor belt under sugar silos trapped airborne sugar dust; an overheated bearing ignited a primary deflagration that shook loose centimeters of settled dust and triggered secondary explosions across the refinery.

> [!tip] Quick fact
> **Occupational safety vs. Process safety:** Low personal injury rates (slips, falls, cuts) do **not** guarantee low catastrophic risk. Process safety tracks **leading indicators** (overdue pressure-valve tests, open Management of Change actions, alarm floods) and **Tier 1 / Tier 2 LOPC** events rather than slip-and-fall counts *(CCPS RBPS; API RP 754)*.

### 1.1 OSHA 29 CFR 1910.119 (14 elements) and threshold quantities

In the United States, OSHA promulgated **29 CFR 1910.119** in 1992 to mandate a systematic management framework for facilities handling highly hazardous chemicals (HHCs). In the Philippines, DOLE OSHS and **RA 11058** establish general workplace safety duties, while **RA 9514** (Revised Fire Code), DENR-EMB Chemical Control Orders (CCO), and DOE downstream oil and LPG rules govern hazardous installations; multinational refineries, food-grade ammonia cold-storage plants, and power plants operating in the Philippines routinely adopt OSHA 1910.119 and CCPS RBPS as their engineering baseline *(OSHA 29 CFR 1910.119; DOLE OSHS)*.

> [!info] Covered Process and Threshold Quantity (TQ)
> Under **OSHA 29 CFR 1910.119(a)**, a process is legally covered by PSM if it contains either:
> 1. A listed toxic or reactive chemical in **Appendix A** at or above its **Threshold Quantity (TQ)**, or
> 2. **10,000 lb** ($\approx 4,536\text{ kg}$) or more of a **Category 1 flammable gas** or **flammable liquid** (flash point $< 37.8\,{}^\circ\text{C}$ / $100\,{}^\circ\text{F}$) in one location.
>
> **Aggregation rule:** Coverage applies **per process, not per plant total**. Interconnected vessels or co-located vessels close enough to be involved in a single release count as **one process** and their inventories add together. Hydrocarbon fuels used solely for workplace consumption (such as a building heating boiler or vehicle fueling tank) and retail facilities are exempt.
>
> *(OSHA 29 CFR 1910.119(a)–(b))*

| Chemical (OSHA 1910.119 Appendix A) | Threshold Quantity, TQ (lb) | Approximate Metric Mass (kg) | Typical Industrial ME Application |
|---|---|---|---|
| **Phosgene** (carbonyl chloride) | 100 | 45 | Specialty chemical synthesis |
| **Methyl isocyanate (MIC)** | 250 | 113 | Chemical intermediate (Bhopal) |
| **Hydrogen fluoride (anhydrous)** | 1,000 | 454 | Refinery alkylation units |
| **Chlorine ($\text{Cl}_2$)** | 1,500 | 680 | Industrial water and cooling-tower treatment |
| **Hydrogen sulfide ($\text{H}_2\text{S}$)** | 1,500 | 680 | Sour gas processing, geothermal steam |
| **Anhydrous ammonia ($\text{NH}_3$)** | 10,000 | 4,536 | Industrial cold-storage and food-plant refrigeration |
| **Ammonia solutions ($> 44\%$ by wt)** | 15,000 | 6,804 | Power-plant SCR $\text{NO}_x$ control |
| **Flammable liquids / gases** | 10,000 | 4,536 | LPG storage, solvent recovery, refineries |

*(OSHA 29 CFR 1910.119 Appendix A, 2024 CFR edition)*

**The 14 Elements of OSHA PSM** interlock so that design, operation, maintenance, and change control never drift apart:
1. **Employee Participation:** Consult operators and technicians in PHAs and give them access to all PSM records.
2. **Process Safety Information (PSI):** Written chemical hazard data (SDS), process technology (PFD, safe upper/lower limits for $T, P$, flow, composition), and equipment data (P&IDs, materials of construction, relief system design basis, electrical area classification).
3. **Process Hazard Analysis (PHA):** Systematic identification of failure scenarios (HAZOP, What-If, FMEA), **revalidated at least every 5 years** *(1910.119(e)(6))*.
4. **Operating Procedures:** Written steps for initial startup, normal operation, temporary operations, emergency shutdown, and normal shutdown; certified current and accurate **annually** *(1910.119(f)(3))*.
5. **Training:** Initial competency verification plus **refresher training at least every 3 years** *(1910.119(g)(2))*.
6. **Contractors:** Screening contractor safety performance, briefing them on process hazards, and enforcing safe work practices.
7. **Pre-Startup Safety Review (PSSR):** Physical verification before introducing hazardous chemicals into new or modified equipment that construction matches design, procedures and training are complete, and PHA/MOC action items are resolved.
8. **Mechanical Integrity (MI):** Written inspection, testing, and preventive maintenance (RAGAGEP: Recognized and Generally Accepted Good Engineering Practices such as ASME BPVC, API 510/570/576) for pressure vessels, piping, relief devices, emergency shutdown systems, controls, and pumps.
9. **Hot Work Permit:** Mandatory permit before welding, cutting, or grinding near covered processes (cross-referenced with PTW in [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]] Section 6.1).
10. **Management of Change (MOC):** Formal technical review **prior to** any change that is not "replacement-in-kind" (changes to chemicals, technology, equipment, procedures, or alarm setpoints).
11. **Incident Investigation:** Initiated **within 48 hours** of any catastrophic release or near-miss; reports retained for **5 years** *(1910.119(m))*.
12. **Emergency Planning and Response:** Site evacuation, chemical release response, and coordination with local fire authorities.
13. **Compliance Audits:** Formal audit of all 14 elements **at least every 3 years**; retain the two most recent audit reports *(1910.119(o))*.
14. **Trade Secrets:** Proprietary formulas cannot be withheld from PHA teams, operating-procedure writers, or medical responders.

> [!tip] Quick fact
> **PSM recurring clocks (OSHA 29 CFR 1910.119):**
> - Operating procedures certification: **every 1 year**
> - Refresher training & Compliance audits: **every 3 years**
> - PHA revalidation & Incident report retention: **every 5 years**
> - Incident investigation start: **within 48 hours**
> - PHA records retention: **life of the process**

> [!example] Worked Example 1. OSHA PSM Threshold Quantity Aggregation
> A food-processing cold-storage plant operates an interconnected industrial refrigeration loop using anhydrous ammonia ($\text{NH}_3$). The high-pressure receiver holds $4,200\text{ lb}$, two surge drums hold $2,600\text{ lb}$ combined, and the evaporators and headers hold $3,800\text{ lb}$. Separately, the wastewater plant 120 m away stores $1,200\text{ lb}$ of chlorine ($\text{Cl}_2$) in cylinders with no shared piping. Determine which processes are covered by OSHA 29 CFR 1910.119. *(Standard PSM compliance problem based on OSHA 29 CFR 1910.119(a)–(b) and Appendix A)*
>
> **Basis.** Interconnected vessels belong to one process; non-interconnected, remote units are evaluated separately.
>
> **Step 1. Sum the interconnected ammonia refrigeration inventory.**
> $$m_{\text{NH}_3} = 4,200\text{ lb} + 2,600\text{ lb} + 3,800\text{ lb} = 10,600\text{ lb}$$
>
> **Step 2. Compare against OSHA Appendix A Threshold Quantities.**
> For anhydrous ammonia, $\text{TQ}_{\text{NH}_3} = 10,000\text{ lb}$.
> $$10,600\text{ lb} \ge 10,000\text{ lb} \implies \text{Covered by PSM}$$
>
> **Step 3. Evaluate the standalone chlorine storage.**
> For chlorine, $\text{TQ}_{\text{Cl}_2} = 1,500\text{ lb}$. Because the chlorine unit is neither interconnected nor co-located with the ammonia loop:
> $$1,200\text{ lb} < 1,500\text{ lb} \implies \text{Not covered by OSHA PSM}$$
>
> > [!success] Answer
> > The **ammonia refrigeration loop ($10,600\text{ lb} \ge 10,000\text{ lb}$)** is a PSM-covered process requiring all 14 elements. The **standalone chlorine system ($1,200\text{ lb} < 1,500\text{ lb}$)** is below the Appendix A threshold and is not covered by 29 CFR 1910.119 (though local DOLE OSHS / DENR hazardous-chemical handling rules still apply).

### 1.2 Inherently safer design (ISD) and independent protection layers (IPL)

Compliance rules manage existing hazards, whereas **Inherently Safer Design (ISD)** removes or shrinks the hazard at the physics level before add-on safety hardware is specified. Proposed by Trevor Kletz and formalized by the Center for Chemical Process Safety (CCPS), ISD maps directly onto the top two tiers of the Hierarchy of Controls ([[Fire protection & industrial safety]] Section 5.2) through four strategies *(CCPS RBPS; Crowl & Louvar, Ch. 1)*:

1. **Minimize (Intensify):** Reduce hazardous inventory in vessels and piping. Example: using plate-and-frame ammonia chillers with a $400\text{ lb}$ charge instead of a flooded shell-and-tube system holding $12,000\text{ lb}$.
2. **Substitute:** Replace a hazardous material or reaction with a less hazardous one. Example: using sodium hypochlorite (bleach) or UV disinfection instead of pressurized liquid chlorine cylinders for cooling-water treatment.
3. **Moderate (Attenuate):** Run the same chemical under gentler conditions (lower temperature, lower pressure, diluted concentration). Example: storing ammonia refrigerated at atmospheric pressure ($-33\,{}^\circ\text{C}$) rather than under high pressure at ambient temperature so less liquid flashes if a pipe leaks.
4. **Simplify:** Eliminate unnecessary complexity that invites operator error or valve lineup mistakes. Example: designing a reactor shell with a Maximum Allowable Working Pressure (MAWP) higher than the maximum dead-head pressure of its feed pump so dead-heading cannot overpressurize the shell.

When a hazard cannot be eliminated by ISD, process engineers build defense-in-depth using **Independent Protection Layers (IPLs)** arranged like concentric onion rings around the process. In James Reason's **Swiss Cheese Model**, each barrier has latent weaknesses ("holes" such as a drifted pressure transmitter, an ignored alarm, or a corroded relief valve spring). A major accident occurs only when holes in every barrier align simultaneously.

![[psm-01-swiss-cheese-ipl.webp|480]]
*Independent Protection Layers (IPL onion, inner prevention to outer mitigation) and Reason's Swiss Cheese Model of Loss of Primary Containment. Drawn from CCPS LOPA and Reason (1997).*

To count as a true **IPL** in risk analysis, a barrier must be **specific** (designed to stop the exact scenario), **independent** (not sharing sensors, controllers, or power supplies with the initiating cause or other IPLs), **dependable** (quantifiable failure probability), and **auditable** (periodically proof-tested and maintained) *(CCPS LOPA, Ch. 4, pp. 61–75)*.

---

## 2. Hazard and operability study (HAZOP) and process hazard analysis (PHA)

Before a mechanical engineer signs off on a piping and instrumentation diagram (P&ID) for a boiler fuel train, an ammonia receiver, or a solvent heat exchanger, a multidisciplinary team must systematically ask how the process can depart from its design intent. Informal brainstorming misses subtle interactions, such as reverse flow from a high-pressure header into a low-pressure tank when a check valve sticks open. A **Process Hazard Analysis (PHA)** replaces ad-hoc guessing with structured protocols *(OSHA 29 CFR 1910.119(e); IEC 61882)*.

| PHA Methodology | Best Engineering Use Case | Core Mechanism | Main Limitation |
|---|---|---|---|
| **Checklist** | Mature, standardized systems (boilers, LPG skids) | Verify compliance against code and company standards | Cannot uncover novel or unique failure interactions |
| **What-If / Checklist** | Simple processes, field modifications, MOC reviews | Structured "What if pump stops?" questions plus checklist | Quality depends heavily on team experience |
| **FMEA** (Failure Modes & Effects Analysis) | Mechanical/electrical assemblies (pumps, compressors, PLC cards) | Bottom-up catalog of each component's failure mode and local/system effect | Poor at capturing multi-component or human-procedure interactions |
| **HAZOP** | Continuous and batch P&IDs (chemical, power, refrigeration plants) | Node-by-node **Parameter + Guide Word = Deviation** brainstorm | Time-intensive; requires accurate, up-to-date P&IDs |
| **Fault Tree (FTA) / Event Tree (ETA)** | High-consequence quantitative risk assessment (QRA) | Top-down Boolean logic (AND/OR gates) or forward branching probabilities | Requires component failure-rate databases; labor-intensive |

*(CCPS Guidelines for Hazard Evaluation Procedures; IEC 61882)*

### 2.1 IEC 61882 HAZOP structure and guide words

> [!info] HAZOP (Hazard and Operability Study)
> A **HAZOP** is a structured, team-based qualitative PHA technique (standardized in **IEC 61882**) that divides a P&ID into discrete sections called **study nodes** (a pipe segment, vessel, or heat exchanger), defines each node's **design intent**, and systematically applies **guide words** to **process parameters** to generate **deviations**.
>
> For every credible deviation, the team records: **Cause $\to$ Consequence (without safeguards) $\to$ Existing Safeguards $\to$ Risk Ranking $\to$ Recommendations/Actions**.
>
> *(IEC 61882:2016)*

| Guide Word | Meaning | Example Parameter | Resulting Deviation & Physical Plant Example |
|---|---|---|---|
| **NO / NONE** | Complete negation of intent | Flow | **No Flow:** Pump trips, suction strainer plugs, or manual valve closed |
| **MORE** | Quantitative increase | Pressure, Temperature, Level | **More Pressure:** Condenser cooling-water failure raises ammonia receiver pressure above MAWP |
| **LESS** | Quantitative decrease | Flow, Temperature | **Less Flow:** Control valve fails partially closed, starving boiler economizer of feedwater |
| **AS WELL AS** | Qualitative addition (impurity/phase) | Composition | **As Well As:** Water leaks into a hot oil system, flashing to steam and overpressurizing the vessel |
| **PART OF** | Qualitative omission | Composition | **Part Of:** Inerting nitrogen supply runs out during solvent blending |
| **REVERSE** | Logical opposite of intent | Flow | **Reverse Flow:** High-pressure steam header backs into condensate return tank past a stuck check valve |
| **OTHER THAN** | Complete substitution | Material / Operation | **Other Than:** Wrong chemical unloaded into storage tank; maintenance/startup mode |
| **EARLY / LATE / BEFORE / AFTER** | Timing or sequence error (batch/startup) | Sequence | **Early:** Opening a vessel drain valve before depressurization is complete |

*(IEC 61882:2016, Table 1)*

> [!tip] Quick fact
> **HAZOP Golden Rules:**
> 1. Never evaluate a consequence assuming safeguards work; always assess the **unmitigated consequence** first, then list safeguards.
> 2. A **credible cause** must be specific ("Control valve PV-101 fails closed due to instrument air loss"), never vague ("valve fails").
> 3. HAZOP teams include a neutral **facilitator (chairman)**, a **scribe**, a **process/mechanical engineer**, an **instrumentation/controls engineer**, and an **experienced plant operator** *(IEC 61882)*.

### 2.2 Worked HAZOP worksheet for a high-pressure ammonia receiver

Consider **Study Node 1** in Figure 2A below: a horizontal high-pressure anhydrous ammonia ($\text{NH}_3$) receiver ($\text{MAWP} = 20\text{ bar-g}$, normal operating pressure $12\text{ bar-g}$ at $34\,{}^\circ\text{C}$) receiving condensed liquid ammonia from an evaporative condenser and feeding plant evaporators.

| Deviation | Credible Cause | Unmitigated Consequence | Existing Safeguards | Action / Recommendation |
|---|---|---|---|---|
| **MORE PRESSURE** | Condenser fan/water pump fails or BPCS pressure controller (PIC) fails, stopping heat rejection | Receiver pressure climbs past $20\text{ bar-g}$ MAWP; vessel rupture and toxic $\text{NH}_3$ cloud release | 1. Independent high-pressure alarm (PAH) with operator trip<br>2. Spring-loaded PSV set at $20\text{ bar-g}$ discharging to safe relief header | Perform LOPA (Example 2) to verify if an independent SIS high-high pressure trip (PSHH $\to$ SDV) is required |
| **MORE LEVEL** | Liquid outlet valve to evaporators closes while compressor continues pumping | Receiver becomes liquid-full ($> 85\%$); hydraulic overpressure on slight warming, liquid slugging back to condenser | Independent high-level switch (LSHH) shuts down compressors | Verify thermal relief valve sizing on blocked-in liquid lines |
| **NO FLOW (Outlet)** | Main liquid solenoid valve fails closed | Evaporators starve; compressor suction drops to vacuum, risking air ingress into $\text{NH}_3$ loop | Low-suction pressure cutout trips compressor above atmospheric pressure | Add periodic calibration of low-suction switch to Mechanical Integrity (MI) schedule |

![[psm-02-hazop-lopa-node.webp|480]]
*A. HAZOP study node for a high-pressure ammonia receiver showing BPCS, alarm, SIS, and PSV barriers. B. Log-scale LOPA frequency reduction waterfall from Example 2. Drawn from IEC 61882 and IEC 61511.*

### 2.3 Layer of protection analysis (LOPA) and SIL allocation (IEC 61511)

HAZOP identifies *what* can go wrong, but it cannot tell an instrument engineer whether a shutdown loop needs a standard single sensor or a redundant, certified **Safety Instrumented System (SIS)**. **Layer of Protection Analysis (LOPA)** bridges qualitative HAZOP and full quantitative risk assessment (QRA) using order-of-magnitude frequency and probability math *(CCPS LOPA; IEC 61511)*.

For a single cause-consequence pair, the **mitigated event frequency** $f_M$ (events/year) equals the **initiating event frequency** $f_{\text{IE}}$ multiplied by any **enabling condition / conditional modifiers** ($P_{\text{cond}}$, such as probability of ignition or occupancy) and the **Probability of Failure on Demand ($\text{PFD}$)** of each **Independent Protection Layer (IPL)**:

$$f_M = f_{\text{IE}} \times P_{\text{cond}} \times \prod_{j=1}^{n} \text{PFD}_j$$

If $f_M$ still exceeds the company's **tolerable target frequency** $f_{\text{target}}$ (typically $10^{-5}\text{ /yr}$ for a single fatality), the gap must be closed by an independent **Safety Instrumented Function (SIF)** whose required $\text{PFD}_{\text{SIF}}$ and **Risk Reduction Factor ($\text{RRF}$)** are:

$$\text{PFD}_{\text{SIF,req}} = \frac{f_{\text{target}}}{f_{\text{intermediate}}}, \qquad \text{RRF}_{\text{req}} = \frac{1}{\text{PFD}_{\text{SIF,req}}} = \frac{f_{\text{intermediate}}}{f_{\text{target}}}$$

Under **IEC 61508** and **IEC 61511** (for low-demand mode, defined as $\le 1$ demand per year), the required $\text{PFD}_{\text{avg}}$ and $\text{RRF}$ map directly into four discrete **Safety Integrity Levels (SIL)**:

| Safety Integrity Level (SIL) | Average Probability of Failure on Demand ($\text{PFD}_{\text{avg}}$) | Equivalent Risk Reduction Factor ($\text{RRF} = 1/\text{PFD}_{\text{avg}}$) | Typical Process-Plant Application |
|---|---|---|---|
| **SIL 1** | $10^{-2} \le \text{PFD}_{\text{avg}} < 10^{-1}$ | $10 < \text{RRF} \le 100$ | Standard single-channel SIS trip (most industrial loops) |
| **SIL 2** | $10^{-3} \le \text{PFD}_{\text{avg}} < 10^{-2}$ | $100 < \text{RRF} \le 1{,}000$ | High-hazard reactors, fired heaters, large ammonia systems (often 1oo2 or 2oo3 voting) |
| **SIL 3** | $10^{-4} \le \text{PFD}_{\text{avg}} < 10^{-3}$ | $1{,}000 < \text{RRF} \le 10{,}000$ | Extreme-consequence runaway reactors, offshore HIPPS (redundant certified hardware) |
| **SIL 4** | $10^{-5} \le \text{PFD}_{\text{avg}} < 10^{-4}$ | $10{,}000 < \text{RRF} \le 100{,}000$ | Nuclear/rail; **avoided in process plants** (redesign via ISD instead) |

*(IEC 61511-1; IEC 61508-1)*

> [!tip] Quick fact
> **Typical LOPA IPL credits (CCPS):**
> - Basic Process Control System (BPCS) loop (only if NOT the initiating cause): $\text{PFD} = 0.1$ ($\text{RRF} = 10$)
> - Independent alarm + trained operator action (with $\ge 10$–$20\text{ min}$ response time): $\text{PFD} = 0.1$
> - Spring-loaded Pressure Safety Valve (PSV) in clean service: $\text{PFD} = 0.01$ ($\text{RRF} = 100$)
> - **Independence trap:** If a BPCS controller causes the overpressure, you **cannot** credit that same BPCS or any alarm sharing its sensor as an IPL!

> [!example] Worked Example 2. LOPA Frequency Calculation and SIL Allocation
> In Study Node 1 (Figure 2A), failure of the BPCS pressure control loop causes high pressure in the ammonia receiver at an initiating frequency $f_{\text{IE}} = 0.2\text{ /yr}$. Two independent protection layers exist: (1) an independent high-pressure alarm (PAH) with operator action ($\text{PFD}_1 = 0.1$), and (2) a clean-service spring-loaded PSV ($\text{PFD}_2 = 0.01$). The plant's tolerable frequency for vessel rupture is $f_{\text{target}} = 1.0 \times 10^{-5}\text{ /yr}$.
> (a) Determine the required $\text{PFD}_{\text{SIF}}$, $\text{RRF}$, and SIL of a proposed independent PSHH-to-SDV shutdown loop.
> (b) Recompute the required SIL if the PSV cannot be credited because of severe fouling ($\text{PFD}_2 = 1.0$). *(CCPS LOPA / IEC 61511 design calculation)*
>
> **Basis.** Low-demand mode; all listed IPLs use separate transmitters, logic, and final elements; $P_{\text{cond}} = 1.0$ (worst-case conservative assumption).
>
> **Step 1. Compute intermediate frequency after IPL 1 and IPL 2 (Part a).**
> $$f_{\text{intermediate}} = f_{\text{IE}} \times \text{PFD}_1 \times \text{PFD}_2 = (0.2\text{ /yr})(0.1)(0.01) = 2.0 \times 10^{-4}\text{ /yr}$$
>
> **Step 2. Compute required $\text{PFD}_{\text{SIF}}$ and $\text{RRF}_{\text{req}}$ (Part a).**
> $$\text{PFD}_{\text{SIF,req}} = \frac{f_{\text{target}}}{f_{\text{intermediate}}} = \frac{1.0 \times 10^{-5}\text{ /yr}}{2.0 \times 10^{-4}\text{ /yr}} = 0.05 = 5.0 \times 10^{-2}$$
> $$\text{RRF}_{\text{req}} = \frac{1}{0.05} = 20$$
> Since $10^{-2} \le 5.0 \times 10^{-2} < 10^{-1}$ (and $10 < 20 \le 100$), this requires **SIL 1**.
>
> **Step 3. Recompute without PSV credit (Part b).**
> $$f_{\text{intermediate, no PSV}} = (0.2\text{ /yr})(0.1) = 2.0 \times 10^{-2}\text{ /yr}$$
> $$\text{PFD}_{\text{SIF,req}} = \frac{1.0 \times 10^{-5}\text{ /yr}}{2.0 \times 10^{-2}\text{ /yr}} = 5.0 \times 10^{-4}, \qquad \text{RRF}_{\text{req}} = 2{,}000$$
> Since $10^{-4} \le 5.0 \times 10^{-4} < 10^{-3}$ (and $1{,}000 < 2{,}000 \le 10{,}000$), removing the PSV credit pushes the requirement to **SIL 3**.
>
> > [!success] Answer
> > (a) With the clean-service PSV credited: $\text{PFD}_{\text{SIF,req}} = 5.0 \times 10^{-2}$, $\text{RRF}_{\text{req}} = 20$, requiring **SIL 1**.
> > (b) Without PSV credit: $\text{PFD}_{\text{SIF,req}} = 5.0 \times 10^{-4}$, $\text{RRF}_{\text{req}} = 2{,}000$, requiring **SIL 3** (demonstrating why mechanical integrity of relief valves is far cheaper than high-SIL electronics).

---

## 3. Flammable vapor-air explosions and inerting

In [[Fire protection & industrial safety]] Section 1.1, we established the fire tetrahedron, and in [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]] Section 5.2, we enforced the confined-space entry ceiling of $< 10\%\text{ LEL}$. Inside process piping, storage tanks, and solvent dryers, however, vapor concentrations swing across the entire range from $0\%$ to $100\%$ fuel. A mixture of flammable vapor and air burns **only** between two physical concentration bounds: too little fuel (lean) cannot generate enough heat to preheat adjacent gas to ignition temperature; too much fuel (rich) lacks enough oxygen molecules to sustain the radical chain reaction *(Crowl & Louvar 4e, Ch. 6, pp. 247–278)*.

### 3.1 Key flammability parameters

> [!info] LFL, UFL, Flash Point, AIT, and LOC
> - **Lower Flammable Limit (LFL or LEL):** The minimum volume percent of fuel vapor in air that propagates a flame away from an ignition source. Below LFL the mixture is **too lean**.
> - **Upper Flammable Limit (UFL or UEL):** The maximum volume percent of fuel vapor in air that propagates a flame. Above UFL the mixture is **too rich** (though any air leak immediately pulls it back into the explosive range).
> - **Flash Point ($T_{\text{fp}}$):** The lowest liquid temperature at which vapor pressure generates a vapor-air mixture at the liquid surface equal to the LFL (momentary flash on external ignition; the **fire point** is typically $5$–$10\,{}^\circ\text{C}$ higher and sustains burning).
> - **Autoignition Temperature (AIT):** The lowest surface or gas temperature that ignites a flammable mixture **without** a spark or open flame.
> - **Limiting Oxygen Concentration (LOC, also MOC):** The minimum volume percent of $\text{O}_2$ in a fuel-$\text{O}_2$-inert mixture below which combustion cannot propagate at **any** fuel concentration.
>
> *(Crowl & Louvar, Ch. 6; NFPA 69)*

| Fuel Gas / Vapor | LFL (vol% in air) | UFL (vol% in air) | Flash Point (${}^\circ\text{C}$) | AIT (${}^\circ\text{C}$) | LOC with $\text{N}_2$ (vol% $\text{O}_2$) | MIE (mJ) |
|---|---|---|---|---|---|---|
| **Methane ($\text{CH}_4$)** | 5.0 | 15.0 | Gas | 537 | 12.0 | 0.28 |
| **Propane ($\text{C}_3\text{H}_8$)** | 2.1 | 9.5 | Gas | 450 | 11.5 | 0.25 |
| **n-Hexane ($\text{C}_6\text{H}_{14}$)** | 1.1 | 7.5 | $-22$ | 225 | 11.9 | 0.24 |
| **Acetone ($\text{C}_3\text{H}_6\text{O}$)** | 2.5 | 12.8 | $-20$ | 465 | 11.5 | 1.15 |
| **Hydrogen ($\text{H}_2$)** | 4.0 | 75.0 | Gas | 500 | 5.0 | 0.017 |
| **Acetylene ($\text{C}_2\text{H}_2$)** | 2.5 | 100.0 | Gas | 305 | N/A (decomposes without $\text{O}_2$) | 0.017 |

*(Crowl & Louvar, Ch. 6; NFPA 69 Annex C; NFPA 77)*

> [!tip] Quick fact
> **Hydrogen and acetylene are extreme ignition hazards:** Their Minimum Ignition Energy ($\text{MIE} \approx 0.017\text{ mJ}$) is more than ten times lower than typical hydrocarbons ($\sim 0.25\text{ mJ}$), and acetylene can decompose explosively even at $0\%\ \text{O}_2$ if compressed above $1.0\text{ bar-g}$ ($15\text{ psig}$).

### 3.2 Le Chatelier's mixing rule and temperature effects

Industrial fuel headers, refinery flare gases, and solvent dryers rarely contain a single pure vapor. For a mixture of $m$ flammable gases in air, **Le Chatelier's Mixing Rule** combines the individual limits using each component's **fuel-only mole fraction** $y_i$ (where $\sum y_i = 1.0$, excluding air):

$$\text{LFL}_{\text{mix}} = \frac{1}{\displaystyle\sum_{i=1}^{m} \frac{y_i}{\text{LFL}_i}}, \qquad \text{UFL}_{\text{mix}} = \frac{1}{\displaystyle\sum_{i=1}^{m} \frac{y_i}{\text{UFL}_i}}$$

Notice the physical form: it is a harmonic mean weighted by fuel fraction. A small fraction of a low-LFL heavy hydrocarbon (such as propane at $2.1\%$) pulls the mixture's LFL down sharply. Le Chatelier's rule is accurate within a few percent for most paraffinic hydrocarbons at LFL, though less reliable at UFL or for mixtures containing hydrogen, carbon disulfide, or halogenated vapors *(Crowl & Louvar 4e, Ch. 6, pp. 247–278)*.

**Temperature and pressure widen the flammable envelope.** Heating a vapor-air mixture supplies sensible enthalpy up front, so less combustion heat is needed to reach the minimum flame temperature. Using the **Burgess-Wheeler / Zabetakis** correlation for hydrocarbons relative to $25\,{}^\circ\text{C}$ (with $T$ in ${}^\circ\text{C}$):

$$\text{LFL}(T) = \text{LFL}_{25}\left[1 - 0.000784\,(T - 25)\right], \qquad \text{UFL}(T) = \text{UFL}_{25}\left[1 + 0.000721\,(T - 25)\right]$$

Increasing pressure above $1\text{ atm}$ has little effect on LFL but **raises UFL substantially**, widening the explosive zone inside high-pressure compressors and reactors *(Crowl & Louvar 4e, Ch. 6, pp. 247–278)*.

> [!example] Worked Example 3. Le Chatelier's Mixing Rule and Temperature Scaling
> A plant fuel-gas stream consists of $70\text{ mol\%}$ methane ($\text{LFL} = 5.0\%$, $\text{UFL} = 15.0\%$), $20\text{ mol\%}$ ethane ($\text{LFL} = 3.0\%$, $\text{UFL} = 12.4\%$), and $10\text{ mol\%}$ propane ($\text{LFL} = 2.1\%$, $\text{UFL} = 9.5\%$) on a dry fuel-only basis.
> (a) Calculate $\text{LFL}_{\text{mix}}$ and $\text{UFL}_{\text{mix}}$ in air at $25\,{}^\circ\text{C}$ and $1\text{ atm}$.
> (b) Estimate $\text{LFL}_{\text{mix}}$ and $\text{UFL}_{\text{mix}}$ if the mixture enters a heated drying oven at $150\,{}^\circ\text{C}$. *(Standard process safety calculation, Crowl & Louvar Ch. 6)*
>
> **Basis.** Dry fuel mole fractions sum to $1.00$ ($0.70 + 0.20 + 0.10 = 1.00$); ideal-gas mixing; Zabetakis hydrocarbon temperature scaling.
>
> **Step 1. Compute $\text{LFL}_{\text{mix}}$ at $25\,{}^\circ\text{C}$.**
> $$\text{LFL}_{\text{mix},25} = \frac{1}{\frac{0.70}{5.0\%} + \frac{0.20}{3.0\%} + \frac{0.10}{2.1\%}} = \frac{1}{0.1400 + 0.0667 + 0.0476} = \frac{1}{0.2543} = 3.93\%$$
>
> **Step 2. Compute $\text{UFL}_{\text{mix}}$ at $25\,{}^\circ\text{C}$.**
> $$\text{UFL}_{\text{mix},25} = \frac{1}{\frac{0.70}{15.0\%} + \frac{0.20}{12.4\%} + \frac{0.10}{9.5\%}} = \frac{1}{0.0467 + 0.0161 + 0.0105} = \frac{1}{0.0733} = 13.64\%$$
>
> **Step 3. Adjust limits to $T = 150\,{}^\circ\text{C}$ ($\Delta T = 150 - 25 = 125\,{}^\circ\text{C}$).**
> $$\text{LFL}_{\text{mix}}(150\,{}^\circ\text{C}) = 3.933\% \left[1 - 0.000784(125)\right] = 3.933\%(0.9020) = 3.55\%$$
> $$\text{UFL}_{\text{mix}}(150\,{}^\circ\text{C}) = 13.638\% \left[1 + 0.000721(125)\right] = 13.638\%(1.0901) = 14.87\%$$
>
> > [!success] Answer
> > (a) At $25\,{}^\circ\text{C}$: $\text{LFL}_{\text{mix}} = \mathbf{3.93\text{ vol\%}}$, $\text{UFL}_{\text{mix}} = \mathbf{13.64\text{ vol\%}}$.
> > (b) At $150\,{}^\circ\text{C}$: $\text{LFL}_{\text{mix}} = \mathbf{3.55\text{ vol\%}}$, $\text{UFL}_{\text{mix}} = \mathbf{14.87\text{ vol\%}}$ (the flammable range widens from $9.71$ to $11.32$ percentage points).

### 3.3 Ternary flammability diagrams and safe purging paths

Suppose a storage tank is full of $100\%$ methane vapor and must be opened for maintenance. If you simply open the manway and blow air in, the composition travels straight down the **Air Line** (connecting $100\%$ fuel to ambient air at $21\%\ \text{O}_2, 79\%\ \text{N}_2$) and passes directly through the **Flammable Zone** between UFL ($15\%$) and LFL ($5\%$). One stray static spark inside that window destroys the tank.

To stay outside the flammable zone at every instant, engineers plot the mixture on a **ternary flammability diagram** (Fuel, $\text{O}_2$, $\text{N}_2$ summing to $100\%$). The leftmost corner of the red flammable triangle is the **LOC Nose** ($12\%\ \text{O}_2$ for methane).
- **Taking a vessel OUT of service (Fuel $\to$ Air):** First purge the fuel with **nitrogen ($\text{N}_2$)** along the left axis until fuel concentration drops below the **Out-of-Service Fuel Concentration (OSFC)** (the fuel-axis intercept of a line from Air tangent to the LOC nose). Only then admit air.
- **Putting a vessel INTO service (Air $\to$ Fuel):** First purge air with **nitrogen** along the bottom axis until oxygen drops below the **LOC** (with the NFPA 69 safety margin). Only then admit fuel.

![[psm-03-flammability-ternary.webp|480]]
*Ternary flammability diagram for methane-oxygen-nitrogen showing the Air Line, Stoichiometric Line, LOC nose, and the safe two-step nitrogen purging path for taking a vessel out of service. Drawn from Crowl & Louvar, Ch. 6.*

### 3.4 NFPA 69 LOC safety margins and nitrogen purging equations

Never operate right at the published LOC. **NFPA 69** (Sections 7.7.2.5 and 7.7.2.8) enforces strict maximum allowable oxygen ceilings based on instrumentation:

| Oxygen Monitoring Arrangement | When $\text{LOC}$ Is High | When $\text{LOC}$ Is Low |
|---|---|---|
| **Continuously monitored** with safety interlocks (NFPA 69 §7.7.2.5) | $\text{LOC} \ge 5\%$: keep $\text{O}_2 \le \text{LOC} - 2.0\text{ vol\%}$ | $\text{LOC} < 5\%$: keep $\text{O}_2 \le 0.60 \times \text{LOC}$ |
| **NOT continuously monitored** (NFPA 69 §7.7.2.8) | $\text{LOC} \ge 7.5\%$: keep $\text{O}_2 \le \text{LOC} - 4.5\text{ vol\%}$ | $\text{LOC} < 7.5\%$: keep $\text{O}_2 \le 0.40 \times \text{LOC}$ |

*(NFPA 69, Standard on Explosion Prevention Systems)*

Three mechanical methods execute nitrogen inerting *(Crowl & Louvar 4e, Ch. 7, pp. 299–332)*:
1. **Pressure purging (pressurize with $\text{N}_2$ to $P_H$, vent to $P_L$, repeat $n$ cycles):** Used for pressure-rated vessels. With pure $\text{N}_2$ ($y_{\text{N}_2,\text{O}_2} = 0$), each cycle dilutes oxygen by $P_L / P_H$:
   $$y_n = y_0 \left(\frac{P_L}{P_H}\right)^n \implies n = \frac{\ln(y_{\text{target}} / y_0)}{\ln(P_L / P_H)}$$
   Total standard volume of $\text{N}_2$ consumed (at $P_L$): $V_{\text{N}_2} = n V \left(\frac{P_H - P_L}{P_L}\right)$. Always round $n$ **up** to the next whole integer.
2. **Vacuum purging (evacuate to $P_L$, break vacuum with $\text{N}_2$ to $P_H = 1\text{ atm}$):** Uses the exact same dilution equation, but consumes far less nitrogen per cycle because the vessel starts under vacuum. Only valid for vessels rated for full or partial vacuum (atmospheric tanks will collapse!).
3. **Sweep-through purging (continuous $\text{N}_2$ flow $Q_{\text{N}_2}$ at $1\text{ atm}$):** Required for atmospheric storage tanks not rated for pressure or vacuum. Assuming ideal well-mixed dilution (same exponential law as confined-space purge ventilation in [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]] Section 5.3):
   $$Q_{\text{N}_2}\, t = V \ln\left(\frac{y_0}{y_{\text{target}}}\right)$$
   In real tanks with dead zones, multiply the ideal volume by a mixing factor $K_{\text{mix}} = 1.5$ to $4$ and verify with an $\text{O}_2$ analyzer.

> [!example] Worked Example 4. Nitrogen Pressure Purging vs. Sweep Purging (NFPA 69)
> A $12\text{ m}^3$ solvent reactor initially contains ambient air ($y_0 = 20.9\text{ vol\% }\text{O}_2$) at $1.013\text{ bar abs}$ and must be inerted with pure nitrogen before admitting toluene vapor ($\text{LOC} = 9.5\text{ vol\% }\text{O}_2$). The reactor does **not** have continuous oxygen monitoring with safety interlocks.
> (a) Determine the maximum allowable $\text{O}_2$ concentration per NFPA 69.
> (b) Calculate the required number of pressure-purge cycles between $P_L = 1.013\text{ bar abs}$ and $P_H = 3.039\text{ bar abs}$ ($2.026\text{ bar-g}$), the final $\text{O}_2$ concentration, and the standard $\text{N}_2$ volume consumed.
> (c) Compare with ideal sweep-through purging at $Q_{\text{N}_2} = 0.80\text{ m}^3\text{/min}$. *(Crowl & Louvar Ch. 7; NFPA 69 §7.7.2.8)*
>
> **Basis.** Ideal gas, isothermal purging, pure $\text{N}_2$ ($0\%\ \text{O}_2$), non-continuous monitoring.
>
> **Step 1. Apply NFPA 69 safety margin (non-continuous monitoring).**
> Since $\text{LOC} = 9.5\% \ge 7.5\%$, subtract $4.5\text{ vol\%}$:
> $$y_{\text{target}} = 9.5\% - 4.5\% = 5.0\text{ vol\% }\text{O}_2$$
>
> **Step 2. Calculate pressure-purge cycles $n$ and round up.**
> $$n = \frac{\ln(y_{\text{target}} / y_0)}{\ln(P_L / P_H)} = \frac{\ln(5.0 / 20.9)}{\ln(1.013 / 3.039)} = \frac{-1.4303}{-1.0986} = 1.302 \implies \mathbf{n = 2\text{ cycles}}$$
>
> **Step 3. Verify final $\text{O}_2$ concentration and total $\text{N}_2$ consumed.**
> $$y_2 = 20.9\% \left(\frac{1.013}{3.039}\right)^2 = 20.9\% \left(\frac{1}{9}\right) = 2.32\text{ vol\% }\text{O}_2 \quad (< 5.0\%\text{ target})$$
> $$V_{\text{N}_2,\text{press}} = n V \left(\frac{P_H - P_L}{P_L}\right) = (2)(12\text{ m}^3)\left(\frac{3.039 - 1.013}{1.013}\right) = 48.0\text{ Sm}^3$$
>
> **Step 4. Compare ideal well-mixed sweep-through purging.**
> $$t_{\text{sweep}} = \frac{V}{Q_{\text{N}_2}} \ln\left(\frac{y_0}{y_{\text{target}}}\right) = \frac{12\text{ m}^3}{0.80\text{ m}^3\text{/min}} \ln\left(\frac{20.9}{5.0}\right) = (15\text{ min})(1.4303) = 21.45\text{ min}$$
> $$V_{\text{N}_2,\text{sweep}} = (0.80\text{ m}^3\text{/min})(21.45\text{ min}) = 17.16\text{ Sm}^3$$
>
> > [!success] Answer
> > (a) Maximum allowable $\text{O}_2 = \mathbf{5.0\text{ vol\%}}$ (versus $7.5\text{ vol\%}$ if continuously monitored).
> > (b) Pressure purging requires **2 cycles** (final $\text{O}_2 = 2.32\%$), consuming $\mathbf{48.0\text{ Sm}^3}$ of $\text{N}_2$.
> > (c) Ideal sweep purging takes $\mathbf{21.5\text{ min}}$ and $\mathbf{17.2\text{ Sm}^3}$ of $\text{N}_2$, though imperfect mixing in real vessels typically doubles or triples sweep consumption, making pressure purging more reliable for complex internals.

---

## 4. Combustible dust explosions and the dust explosion pentagon

Walk into a flour mill, rice-husk biomass boiler house, sugar refinery, coal-pulverizing plant, or aluminum buffing shop and you will see piles of solid powder that barely smolder if touched with a match. Suspend that exact same powder in air inside a bucket elevator or baghouse, however, and it detonates a steel building off its foundation. The physics is pure geometry: for a spherical particle of diameter $d_p$, the **surface-area-to-volume ratio** scales as $6 / d_p$. Grinding a $10\text{ mm}$ sugar cube into $50\,\mu\text{m}$ dust increases its exposed reaction surface area by a factor of $200$. Once dispersed in air, each particle sits surrounded by oxygen, burning in milliseconds and generating a rapid pressure wave *(Eckhoff 3e, Ch. 1, pp. 1–42; NFPA 660)*.

### 4.1 The dust explosion pentagon and secondary explosions

A flash fire in open air needs only the three fire-triangle elements plus dispersion. A **dust explosion** requires all five sides of the **Dust Explosion Pentagon**:
1. **Combustible dust (fuel):** Any finely divided solid that burns in air (typically particles $< 420$–$500\,\mu\text{m}$, passing a U.S. No. 40 sieve, including agricultural products, wood, coal, plastics, pharmaceuticals, and metals like aluminum or magnesium).
2. **Oxidizer:** Atmospheric oxygen above the dust's LOC.
3. **Ignition source:** Hot bearing, tramp-metal spark in a hammermill, welding slag, smoldering ember, or electrostatic discharge exceeding the dust's MIE or MIT.
4. **Dispersion:** Dust suspended as a cloud at or above its **Minimum Explosible Concentration (MEC)**, typically $20$–$60\text{ g/m}^3$ (dense enough that visibility drops below roughly $1\text{ m}$).
5. **Confinement:** An enclosure (silo, cyclone, duct, baghouse, or room) that traps expanding combustion gases so pressure builds destructively.

**Primary vs. Secondary Dust Explosions.** Most fatalities come from the **secondary explosion**, not the primary one. A small primary deflagration inside a dust collector or conveyor sends a weak pressure wave into the surrounding building. That pressure wave lifts settled fugitive dust from rafters, cable trays, and ledges into a massive airborne cloud, and the trailing flame front ignites the entire room. Under **NFPA 660** (which consolidated NFPA 652 and five commodity-specific standards effective December 6, 2024), a fugitive dust layer as thin as **$1/32\text{ inch}$ ($\approx 0.8\text{ mm}$, about the thickness of a paperclip)** covering more than $5\%$ of the floor area constitutes an actionable secondary-explosion hazard *(NFPA 660; NFPA 652/654)*.

> [!tip] Quick fact
> **Housekeeping rule for combustible dust (NFPA 660):** Never clean settled combustible dust with **compressed-air blowdown** or dry sweeping, because that lifts dust into a dispersed cloud (Side 2 of the pentagon). Use Class II, Division 1 / Zone 21 rated explosion-proof vacuums and keep settled layers below **$0.8\text{ mm}$ ($1/32\text{ in}$)**.

### 4.2 Dust explosibility ($K_{\text{st}}$) and hybrid mixtures

Unlike gases, dust explosibility cannot be predicted reliably from chemical formula alone because particle size distribution, moisture, and shape dominate flame speed. Engineers test a representative sample in a standardized **20-L Siwek sphere** (or $1\text{ m}^3$ vessel) under **ASTM E1226** to measure the peak overpressure $P_{\max}$ and the steepest pressure-rise slope $(dP/dt)_{\max}$.

Because $(dP/dt)_{\max}$ decreases in larger vessels (the flame takes longer to cross a larger radius), Bartknecht's **Cube-Root Law** normalizes the rate of pressure rise into a volume-independent material constant called the **Deflagration Index $K_{\text{st}}$** (where "St" stands for German *Staub*, dust):

$$K_{\text{st}} = \left(\frac{dP}{dt}\right)_{\max} V^{1/3} \qquad [\text{bar}\cdot\text{m/s}]$$

where $(dP/dt)_{\max}$ is in $\text{bar/s}$ and $V$ is the test-vessel volume in $\text{m}^3$ (for a 20-L sphere, $V = 0.020\text{ m}^3$ and $V^{1/3} = 0.27144\text{ m}$).

![[psm-04-dust-pentagon-kst.webp|480]]
*A. The Dust Explosion Pentagon (fire triangle plus dispersion and confinement). B. ASTM E1226 20-L sphere overpressure trace showing $P_{\max}$, maximum pressure-rise tangent $(dP/dt)_{\max}$, and St hazard classes. Drawn from Eckhoff and ASTM E1226.*

| Dust Hazard Class | $K_{\text{st}}$ Range ($\text{bar}\cdot\text{m/s}$) | Explosion Violence | Representative Industrial Dusts |
|---|---|---|---|
| **St 0** | $0$ | Non-explosible | Silica sand, limestone, Portland cement, fully oxidized ash |
| **St 1** | $1$ to $200$ | Weak to moderate | Coal ($80$–$140$), wood flour ($100$–$190$), sugar ($130$–$150$), grain/rice husk |
| **St 2** | $201$ to $300$ | Strong | Fine wood dust, organic pigments, cellulose, epoxy resin, toner |
| **St 3** | $> 300$ | Very strong | Fine aluminum ($350$–$600+$), magnesium, titanium, silicon metal dust |

*(Eckhoff 3e, Ch. 1, p. 29; NFPA 68 Table A.6.1)*

**Critical additional dust metrics:**
- **Minimum Ignition Temperature of a Cloud ($T_{\text{cloud}}$ or $\text{MIT}_c$)** vs. **Layer ($T_{\text{layer}}$ or $\text{MIT}_l$, measured at $5\text{ mm}$):** A settled dust layer insulates itself and smolders at temperatures $100$–$200\,{}^\circ\text{C}$ **lower** than a suspended cloud. Hot motor casings and bearings must therefore be capped below the stricter of the two (Section 6.1).
- **Hybrid mixtures:** When a combustible dust mixes with a flammable gas or solvent vapor (common in coal mines with methane, or pharmaceutical dryers with ethanol vapor), the mixture can explode even when the gas is **below its LFL** and the dust is **below its MEC**, while MIE drops toward the gas's low MIE *(Eckhoff 3e, Ch. 1, pp. 1–42; NFPA 660)*.
- **Dust Hazard Analysis (DHA):** Mandated by **NFPA 660** (formerly NFPA 652) for all facilities handling combustible dusts; it systematically reviews every piece of equipment (mills, dryers, cyclones, silos, conveyors, ductwork) and building compartment, and must be revalidated every **5 years**.

---

## 5. Explosion dynamics, venting, suppression, and isolation

Not all explosions travel at the same speed or exert the same structural load. Understanding the gas-dynamic regime determines whether a simple rupture panel can save a vessel or whether the vessel will shatter before a vent even opens *(Crowl & Louvar, Ch. 6; NFPA 68; NFPA 69)*.

### 5.1 Deflagration, detonation, and BLEVE regimes

> [!info] Deflagration vs. Detonation
> - **Deflagration:** A combustion wave that propagates at **subsonic speed** ($1$ to $300\text{ m/s}$, $M < 1$) relative to the unreacted mixture, driven by heat conduction and radical diffusion. Because the pressure wave outruns the flame front, pressure rises relatively uniformly inside a vessel to roughly **$7$ to $10\text{ bar-g}$** (for hydrocarbons/dusts starting at $1\text{ atm}$), which gives explosion vents and suppression systems tens of milliseconds to act.
> - **Detonation:** A combustion wave coupled directly to a **supersonic shock wave** ($1,500$ to $3,000\text{ m/s}$, $M > 1$), where adiabatic shock compression instantaneously ignites the fuel ahead of it. Peak Chapman-Jouguet pressures reach **$15$ to $20+\text{ bar-g}$** (and reflected shock pressures exceed $40\text{ bar-g}$). Standard vents and suppression bottles **cannot** stop a detonation.
>
> *(Crowl & Louvar, Ch. 6; NFPA 69)*

**Deflagration-to-Detonation Transition (DDT):** Inside long pipes or congested ducts ($L/D > 20$–$50$), turbulence generated by elbows, valves, and wall roughness stretches the flame front and accelerates a subsonic deflagration into a supersonic detonation within meters. This is why flame arrestors must be installed close to ignition sources and rated specifically for **detonation** (end-of-line vs. in-line detonation arrestors) when long pipe runs exist.

**Two major open-plant explosion scenarios:**
1. **Vapor Cloud Explosion (VCE):** A large leak of flammable gas or flashing liquid forms an unconfined cloud; ignition in open flat terrain usually produces only a flash fire, but ignition inside **congested pipe racks or process modules** generates severe turbulence and damaging blast overpressures ($0.1$–$1.0\text{ bar}$).
2. **BLEVE (Boiling Liquid Expanding Vapor Explosion):** Occurs when a vessel holding a liquefied gas under pressure above its atmospheric boiling point (such as an LPG bullet tank) is heated by an external fire. Fire impingement on the unwetted vapor space weakens the steel shell until it ruptures catastrophically; the entire liquid inventory flashes instantaneously into vapor, throws steel fragments, and ignites into a large thermal fireball. Water-deluge cooling sprays ([[Fire protection & industrial safety]] Section 3.2) and properly sloped drainage prevent fire impingement on the vapor space.

### 5.2 NFPA 68 deflagration venting and NFPA 69 isolation

When inerting is impractical (such as in air-swept baghouses, spray dryers, or grain silos), **NFPA 68** protects the enclosure by cutting a sacrificial weak area called an **explosion vent (rupture panel)** that bursts at a low static activation pressure $P_{\text{stat}}$ (typically $0.05$–$0.15\text{ bar-g}$). Venting hot gases and unburned dust safely outdoors caps the internal peak pressure at the **reduced explosion pressure $P_{\text{red}}$**, which must stay strictly below the enclosure's structural strength $P_{\text{es}}$ ($P_{\text{red}} < P_{\text{es}}$).

For a compact enclosure ($L/D \le 2$) handling combustible dust with a low-inertia vent panel ($P_{\text{red}} \le 1.5\text{ bar-g}$, initial pressure $1\text{ atm}$), **NFPA 68** gives the baseline vent area $A_{v0}$ ($\text{m}^2$):

$$A_{v0} = 10^{-4}\left(1 + 1.54\,P_{\text{stat}}^{4/3}\right) K_{\text{st}}\, V^{3/4} \sqrt{\frac{P_{\max}}{P_{\text{red}}} - 1}$$

where $P_{\text{stat}}, P_{\max}, P_{\text{red}}$ are in $\text{bar-g}$, $K_{\text{st}}$ is in $\text{bar}\cdot\text{m/s}$, and $V$ is the enclosure volume in $\text{m}^3$. Notice the physical scaling: doubling vessel strength ($P_{\text{red}}$) reduces the required vent area, while a more violent dust (higher $K_{\text{st}}$) or higher opening pressure ($P_{\text{stat}}$) demands a larger vent. (Elongated silos with $L/D > 2$ or vent ducts require additional NFPA 68 multiplier corrections.)

![[psm-05-venting-suppression.webp|480]]
*A. Enclosure overpressure traces comparing unvented deflagration, NFPA 68 venting, and NFPA 69 HRD suppression against vessel strength $P_{\text{es}}$. B. Protected industrial dust collector combining venting, passive flap isolation, rotary airlock flame choke, and HRD suppression. Drawn from NFPA 68 and NFPA 69.*

**NFPA 69 Explosion Prevention and Mitigation Systems** complement or replace venting when vents cannot discharge safely outdoors (e.g., indoor toxic-dust collectors):
- **Oxidant concentration reduction (inerting):** Covered in Section 3.4.
- **Combustible concentration reduction:** High-volume ventilation keeping vapor concentration strictly below **$25\%$ LFL** (or $60\%$ LFL with continuous interlocked monitoring).
- **Deflagration suppression (HRD):** Optical/pressure sensors detect an incipient pressure rise ($\sim 0.05\text{ bar-g}$) within $5$–$15\text{ ms}$ and fire **High-Rate Discharge (HRD)** pressurized canisters of dry chemical (typically sodium bicarbonate or monoammonium phosphate) into the vessel to quench the flame before $P_{\text{red}}$ exceeds $\sim 0.25$–$0.35\text{ bar-g}$.
- **Explosion isolation (critical to stop propagation through ducts!):** A vented collector still blasts flame backward through dirty-air ducts into the workroom unless isolated by **passive isolation flap valves** (slammed shut by the pressure wave), **fast-acting mechanical knife-gate valves**, **chemical isolation HRD barriers**, or **NFPA 69-rated rotary airlocks** (tight vane-to-housing tip clearance $\le 0.2\text{ mm}$ and at least two vanes sealing on each side at all times).

> [!example] Worked Example 5. Dust $K_{\text{st}}$ Classification and NFPA 68 Vent Sizing
> An industrial biomass plant tests wood-pulp dust in a standardized $20\text{-L}$ ($0.020\text{ m}^3$) ASTM E1226 sphere and records $P_{\max} = 8.4\text{ bar-g}$ and $(dP/dt)_{\max} = 580\text{ bar/s}$. The dust is collected in an outdoor cyclone of volume $V = 25\text{ m}^3$ ($L/D = 1.8 \le 2.0$) with enclosure strength $P_{\text{es}} = 0.75\text{ bar-g}$.
> (a) Compute $K_{\text{st}}$ and classify the dust hazard class.
> (b) Size the required low-inertia explosion vent area $A_{v0}$ under NFPA 68 for a vent static burst pressure $P_{\text{stat}} = 0.10\text{ bar-g}$ and target reduced pressure $P_{\text{red}} = 0.50\text{ bar-g}$ (providing safety margin below $P_{\text{es}}$). *(ASTM E1226; NFPA 68 Ch. 8)*
>
> **Basis.** $L/D \le 2.0$, atmospheric initial pressure, unobstructed low-inertia vent panel discharging directly outdoors (no vent duct penalty).
>
> **Step 1. Compute $K_{\text{st}}$ from the cube-root law and classify.**
> $$V_{\text{test}}^{1/3} = (0.020\text{ m}^3)^{1/3} = 0.27144\text{ m}$$
> $$K_{\text{st}} = \left(\frac{dP}{dt}\right)_{\max} V_{\text{test}}^{1/3} = (580\text{ bar/s})(0.27144\text{ m}) = 157.44\text{ bar}\cdot\text{m/s}$$
> Because $1 \le 157.44 \le 200\text{ bar}\cdot\text{m/s}$, the dust is **Class St 1**.
>
> **Step 2. Evaluate the NFPA 68 vent-sizing factors.**
> $$1 + 1.54\,P_{\text{stat}}^{4/3} = 1 + 1.54\,(0.10)^{4/3} = 1 + 1.54\,(0.04642) = 1.0715$$
> $$V^{3/4} = (25)^{0.75} = 11.1803$$
> $$\sqrt{\frac{P_{\max}}{P_{\text{red}}} - 1} = \sqrt{\frac{8.4}{0.50} - 1} = \sqrt{15.8} = 3.9749$$
>
> **Step 3. Calculate required vent area $A_{v0}$.**
> $$A_{v0} = 10^{-4}(1.0715)(157.44)(11.1803)(3.9749) = 0.750\text{ m}^2$$
> An equivalent square rupture panel has side length $\sqrt{0.750} = 0.866\text{ m}$ (for example, a standard $0.90\text{ m} \times 0.90\text{ m} = 0.81\text{ m}^2$ panel).
>
> > [!success] Answer
> > (a) $K_{\text{st}} = \mathbf{157.4\text{ bar}\cdot\text{m/s}}$ (**Class St 1**).
> > (b) Minimum vent area $A_{v0} = \mathbf{0.750\text{ m}^2}$ (specify at least a $0.81\text{ m}^2$ panel discharging to an unoccupied safe zone, paired with NFPA 69 inlet duct isolation).

---

## 6. Hazardous area classification and static electricity

In [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]] Section 3, we treated electrical hardware from a human shock and arc-flash perspective. Inside flammable gas plants, paint booths, fuel pump rooms, and grain elevators, an ordinary motor starter or thermostat relay produces tiny contact arcs every time it switches, which is more than enough energy to ignite vapors or dust clouds. **Hazardous (Classified) Area Classification** maps exactly where explosive atmospheres exist so engineers install appropriately rated **Ex** or **explosion-proof** equipment *(NEC Articles 500, 505, 506; IEC 60079)*.

### 6.1 NEC Class/Division vs. IEC 60079 zones and temperature classes

Two classification systems dominate worldwide industrial plants (the Philippine Electrical Code adopts the NEC framework while many international EPC projects use IEC 60079 / ATEX):

| Hazard Likelihood | IEC 60079 Gas Zone | IEC 60079 Dust Zone | Closest NEC Equivalent | Equipment Protection Level (EPL) |
|---|---|---|---|---|
| **Present continuously or for long periods** (e.g., inside tank vapor space or silo) | **Zone 0** | **Zone 20** | Class I / II, **Division 1** | **Ga / Da** (very high; safe with 2 independent faults) |
| **Likely to occur occasionally in normal operation** (e.g., around tank vents, drum filling) | **Zone 1** | **Zone 21** | Class I / II, **Division 1** | **Gb / Db** (high; safe with 1 fault) |
| **Not likely in normal operation; short duration if fault occurs** (e.g., flanged piping, outdoor refinery) | **Zone 2** | **Zone 22** | Class I / II, **Division 2** | **Gc / Dc** (enhanced; safe in normal operation) |

*(NEC Articles 500, 505, 506; IEC 60079-10-1 & 60079-10-2)*

**Material Groups:**
- **NEC Class I (Flammable Gases/Vapors):** Group A (acetylene), Group B (hydrogen), Group C (ethylene), Group D (propane, methane, gasoline). In IEC 60079, **Group IIC** covers acetylene and hydrogen (most severe), **IIB** covers ethylene, and **IIA** covers propane and methane.
- **NEC Class II (Combustible Dusts):** Group E (conductive metal dusts like aluminum/magnesium), Group F (carbonaceous dusts like coal), Group G (agricultural/plastic/wood dusts). In IEC 60079, **IIIC** is conductive dust, **IIIB** is non-conductive dust, and **IIIA** is combustible flyings (NEC Class III).

**Temperature Class (T-Code):** Even without an electrical spark, a hot motor casing or light fixture can autoignite vapor or smolder a dust layer. Equipment carries a T-code specifying its **maximum external surface temperature** at $40\,{}^\circ\text{C}$ ambient:
- **T1:** $450\,{}^\circ\text{C}$, **T2:** $300\,{}^\circ\text{C}$, **T3:** $200\,{}^\circ\text{C}$, **T4:** $135\,{}^\circ\text{C}$, **T5:** $100\,{}^\circ\text{C}$, **T6:** $85\,{}^\circ\text{C}$.
- For **gases/vapors**, choose a T-code strictly below the gas's AIT (e.g., n-hexane has $\text{AIT} = 225\,{}^\circ\text{C}$, so T3 at $200\,{}^\circ\text{C}$ is required; T2 at $300\,{}^\circ\text{C}$ is illegal).
- For **combustible dusts** (IEC 60079-14), the maximum equipment surface temperature must satisfy **both** cloud and $5\text{ mm}$ layer limits:
  $$T_{\max,\text{surface}} \le \min\left(\frac{2}{3}\,T_{\text{cloud}},\; T_{\text{layer},5\text{mm}} - 75\text{ K}\right)$$

**Key Ex protection concepts:**
- **Explosion-proof / Flameproof (`Ex d`):** Heavy cast housing built to **contain** an internal explosion and cool escaping hot gases through precision machined flamepath flanges below the outside ignition temperature.
- **Intrinsic safety (`Ex i`, mandatory option for Zone 0 / 20):** Limits electrical voltage and current via Zener/galvanic barriers so that even a short circuit cannot release energy exceeding the gas's MIE.
- **Pressurized / Purged (`Ex p`):** Maintains positive clean-air or nitrogen overpressure inside an enclosure (such as a motor or analyzer cabinet) so flammable gas cannot enter.

### 6.2 Static electricity ignition physics and NFPA 77 grounding

Flowing low-conductivity liquids (diesel, toluene, hexane), pneumatic powder conveying, belt drives, and even an operator walking across an epoxy floor in rubber boots separate electric charges by friction (triboelectric charging). If that charge accumulates on an **ungrounded conductor** (a metal drum, a hose nozzle, or a human body) of capacitance $C$ to a voltage $V$, the stored electrostatic energy available for a single spark discharge is:

$$E = \frac{1}{2} C V^2$$

Whenever $E \ge \text{MIE}$, a spark ignites the surrounding flammable atmosphere. A human body has typical capacitance $C \approx 100$–$200\text{ pF}$ and easily charges to $5$–$15\text{ kV}$ in dry plant air, storing $2$ to $20\text{ mJ}$ of energy: enough to ignite almost any hydrocarbon vapor ($\text{MIE} \approx 0.25\text{ mJ}$) and many fine dusts *(NFPA 77; Crowl & Louvar, Ch. 7)*.

![[psm-06-area-zones-static.webp|480]]
*A. IEC 60079 Zones 0, 1, and 2 around an atmospheric flammable liquid storage tank with NFPA 77 bonding and grounding ($R < 10\ \Omega$). B. Log-scale comparison of an $8\text{ kV}$ human static spark ($4.80\text{ mJ}$) against vapor and dust Minimum Ignition Energies. Drawn from IEC 60079-10-1 and NFPA 77.*

**Engineering controls under NFPA 77 and API RP 2003:**
1. **Bonding and Grounding:** **Bonding** connects two conductive objects (such as a tanker truck and a receiving tank) with a heavy copper cable so their potential difference $\Delta V = 0$. **Grounding (earthing)** connects the bonded assembly to true earth. For metallic equipment, **NFPA 77** and **IEC TS 60079-32-1** specify a maximum resistance to earth of **$R < 10\ \Omega$** (higher resistance signals loose clamps or corrosion).
2. **Conductivity and Charge Relaxation Time ($\tau$):** Non-conductive liquids (conductivity $\sigma < 50\text{ pS/m}$, such as pure hydrocarbons) hold static charge inside the liquid bulk even inside a grounded metal tank. Charge decays exponentially with time constant:
   $$\tau = \frac{\varepsilon_r \varepsilon_0}{\sigma}$$
   where $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$, $\varepsilon_r$ is relative permittivity ($\approx 2.0$–$2.3$ for hydrocarbons), and $\sigma$ is liquid conductivity in $\text{S/m}$. Allowing a residence/settling time of $3\tau$ dissipates $95\%$ of the charge before sampling or gauging.
3. **Eliminate splash filling and cap velocity:** Use **submerged dip pipes** (bottom filling) and restrict initial pipe velocity to $v \le 1\text{ m/s}$ until the fill pipe outlet is submerged, because free-falling droplets generate massive charge clouds.

> [!tip] Quick fact
> **Bonding vs. Grounding (NFPA 77):** Grounding a storage tank does **not** protect a non-conductive plastic drum or a floating ungrounded hose coupling. Always **bond** conductive transfer containers together **before** opening valves ("Clamp On First, Clamp Off Last") and verify earth resistance $< 10\ \Omega$.

> [!example] Worked Example 6. Static Spark Energy vs. MIE and Liquid Charge Relaxation
> (a) A plant technician wearing insulating rubber-soled boots (capacitance $C = 150\text{ pF}$) accumulates a static potential of $V = 8.0\text{ kV}$ while handling plastic liners near a solvent drum-filling station. Compute the spark energy $E$ in $\text{mJ}$ and assess ignition risk for hexane vapor ($\text{MIE} = 0.24\text{ mJ}$), acetone vapor ($\text{MIE} = 1.15\text{ mJ}$), and cornstarch dust ($\text{MIE} = 30\text{ mJ}$).
> (b) Low-conductivity kerosene ($\varepsilon_r = 2.1$, $\sigma = 5.0\text{ pS/m} = 5.0 \times 10^{-12}\text{ S/m}$) is pumped into a grounded storage tank. Calculate the charge relaxation time $\tau$ and the $95\%$ charge-decay waiting time ($3\tau$). *(NFPA 77; Crowl & Louvar Ch. 7)*
>
> **Basis.** Capacitive spark discharge $E = \frac{1}{2}CV^2$; $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$; exponential decay $q(t) = q_0 e^{-t/\tau}$.
>
> **Step 1. Compute electrostatic spark energy (Part a).**
> $$E = \frac{1}{2} C V^2 = \frac{1}{2}(150 \times 10^{-12}\text{ F})(8{,}000\text{ V})^2 = 4.80 \times 10^{-3}\text{ J} = 4.80\text{ mJ}$$
>
> **Step 2. Compare $E = 4.80\text{ mJ}$ against each MIE.**
> - Hexane ($0.24\text{ mJ}$): $4.80\text{ mJ} \gg 0.24\text{ mJ} \implies \mathbf{Ignites\ easily}$ ($20\times$ MIE)
> - Acetone ($1.15\text{ mJ}$): $4.80\text{ mJ} > 1.15\text{ mJ} \implies \mathbf{Ignites}$ ($4.2\times$ MIE)
> - Cornstarch dust ($30\text{ mJ}$): $4.80\text{ mJ} < 30\text{ mJ} \implies \mathbf{Insufficient}$ (unless a hybrid solvent vapor is present)
>
> **Step 3. Compute charge relaxation time $\tau$ and $3\tau$ (Part b).**
> $$\tau = \frac{\varepsilon_r \varepsilon_0}{\sigma} = \frac{(2.1)(8.854 \times 10^{-12}\text{ F/m})}{5.0 \times 10^{-12}\text{ S/m}} = 3.72\text{ s}$$
> $$t_{95\%} = 3\tau = 3(3.72\text{ s}) = 11.16\text{ s}$$
>
> > [!success] Answer
> > (a) Spark energy $E = \mathbf{4.80\text{ mJ}}$, which readily ignites **hexane** and **acetone** vapors (requiring static-dissipative footwear and grounding straps) but is below the $30\text{ mJ}$ MIE of pure cornstarch dust.
> > (b) Relaxation time $\tau = \mathbf{3.72\text{ s}}$; wait at least $3\tau \approx \mathbf{11.2\text{ s}}$ (NFPA 77 recommends $\ge 30\text{ s}$ minimum in tanks) before manual gauging or sampling.

---

## 7. Self-checks

> [!question]- 1. Why can a facility with a zero lost-time injury rate still be one shift away from a major process explosion?
> > [!success]- Answer
> > Occupational injury rates measure high-frequency, low-consequence personal hazards (slips, cuts, pinching), whereas process safety prevents low-frequency, high-consequence Loss of Primary Containment (LOPC). Latent failures in process barriers (overdue PSV tests, bypassed SIS interlocks, unreviewed MOCs) stay invisible in personal injury statistics until holes align in the Swiss Cheese model.

> [!question]- 2. A plant runs three separate $4,000\text{ lb}$ anhydrous ammonia refrigeration units connected to a common high-pressure condenser header. Is this process covered by OSHA 29 CFR 1910.119?
> > [!success]- Answer
> > Yes. Under 29 CFR 1910.119(b), interconnected vessels are treated as a single process. The aggregate inventory is $3 \times 4,000 = 12,000\text{ lb}$, which exceeds the $10,000\text{ lb}$ Appendix A Threshold Quantity for anhydrous ammonia.

> [!question]- 3. During a LOPA review, an initiating event occurs when pressure transmitter PT-101 fails low, causing the BPCS to overpressurize a vessel. Can the team credit a high-pressure alarm (PAH-101) wired to that same transmitter PT-101 as an Independent Protection Layer ($\text{PFD} = 0.1$)?
> > [!success]- Answer
> > No. An IPL must be strictly independent of the initiating cause. Because PAH-101 shares the failed sensor PT-101, both fail simultaneously from a single common-cause fault ($\text{PFD} = 1.0$, zero credit).

> [!question]- 4. A vessel initially containing air ($20.9\%\ \text{O}_2$) at $1.0\text{ bar abs}$ is vacuum-purged down to $0.25\text{ bar abs}$ and refilled with pure nitrogen to $1.0\text{ bar abs}$. How many cycles are required to bring $\text{O}_2$ below $4.0\text{ vol\%}$?
> > [!success]- Answer
> > Using $n = \frac{\ln(4.0 / 20.9)}{\ln(0.25 / 1.0)} = \frac{-1.6535}{-1.3863} = 1.193$, round up to **$n = 2$ cycles**. After 2 cycles, $y_2 = 20.9\%(0.25)^2 = 1.31\text{ vol\% }\text{O}_2$.

> [!question]- 5. A combustible dust has $K_{\text{st}} = 220\text{ bar}\cdot\text{m/s}$. What is its St class, and what $(dP/dt)_{\max}$ would be measured in a $20\text{-L}$ ($0.020\text{ m}^3$) sphere versus a $1\text{ m}^3$ vessel?
> > [!success]- Answer
> > Since $201 \le 220 \le 300$, it is **Class St 2**. By the cube-root law, $(dP/dt)_{\max} = K_{\text{st}} / V^{1/3}$: in the $1\text{ m}^3$ vessel it is **$220.0\text{ bar/s}$**, whereas in the smaller $20\text{-L}$ sphere ($V^{1/3} = 0.27144\text{ m}$) it is $220 / 0.27144 = \mathbf{810.5\text{ bar/s}}$.

> [!question]- 6. Why is installing an NFPA 68 explosion vent on an indoor baghouse insufficient on its own without NFPA 69 duct isolation?
> > [!success]- Answer
> > First, venting indoors blasts a fireball and burning dust directly into the occupied workspace (unless a listed flameless venting device or safe outdoor vent duct is used). Second, without isolation (flap valve, knife-gate, or rotary airlock), the deflagration flame propagates backward through inlet ducts into the plant, where it lifts settled dust and ignites a secondary explosion.

> [!question]- 7. A combustible dust has a cloud ignition temperature $T_{\text{cloud}} = 420\,{}^\circ\text{C}$ and a $5\text{ mm}$ layer ignition temperature $T_{\text{layer}} = 260\,{}^\circ\text{C}$. What is the maximum permissible motor surface temperature under IEC 60079-14, and which T-class (T3 or T4) is required?
> > [!success]- Answer
> > Compute both limits: $\frac{2}{3}(420) = 280\,{}^\circ\text{C}$ and $260 - 75 = 185\,{}^\circ\text{C}$. The governing limit is **$185\,{}^\circ\text{C}$**. Because T3 allows up to $200\,{}^\circ\text{C}$ ($> 185\,{}^\circ\text{C}$, unsafe), you must specify **T4 ($135\,{}^\circ\text{C}$)**.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. PSM Coverage and LOPA / SIL Allocation
- **Spot it:** Inventory in lb across vessels, or initiating frequency $f_{\text{IE}}$, IPL PFDs, and target frequency $f_{\text{target}}$.
- **3-Minute Steps:**
  1. For PSM: sum only **interconnected or co-located** vessels; compare against Appendix A TQ ($10,000\text{ lb}$ for $\text{NH}_3$ or flammables, $1,500\text{ lb}$ for $\text{Cl}_2/\text{H}_2\text{S}$).
  2. For LOPA: multiply $f_{\text{inter}} = f_{\text{IE}} \times P_{\text{cond}} \times \prod \text{PFD}_j$.
  3. Compute $\text{RRF}_{\text{req}} = f_{\text{inter}} / f_{\text{target}}$ and map decade bands: $10$–$100$ (SIL 1), $100$–$1,000$ (SIL 2), $1,000$–$10,000$ (SIL 3).
- **Traps & conventions:** Never credit a BPCS or alarm that shares a sensor with the initiating cause.
- **Sanity check:** Every order of magnitude ($10\times$) of risk gap adds one SIL level; if $\text{RRF} > 10{,}000$, redesign the process via ISD instead of specifying SIL 4.

### Pattern 2. Mixture Flammability (Le Chatelier) and Nitrogen Inerting
- **Spot it:** Gas mixture percentages with individual LFLs/UFLs, or vessel purging to a target $\text{O}_2$ concentration below LOC.
- **3-Minute Steps:**
  1. Verify fuel mole fractions $y_i$ sum to $1.00$ (fuel-only basis), then compute $\text{LFL}_{\text{mix}} = 1 / \sum(y_i / \text{LFL}_i)$.
  2. Apply NFPA 69 margin first: subtract $2\%$ (continuous monitoring, $\text{LOC} \ge 5\%$) or $4.5\%$ (non-continuous, $\text{LOC} \ge 7.5\%$).
  3. For pressure/vacuum purging, use **absolute** pressures in $n = \ln(y_{\text{target}}/y_0) / \ln(P_L/P_H)$ and round **up** to an integer.
- **Traps & conventions:** Using gauge pressure instead of absolute pressure in $P_L / P_H$ produces division by zero or negative logs; forgetting to round $n$ up leaves $\text{O}_2$ above target.
- **Sanity check:** $\text{LFL}_{\text{mix}}$ must lie strictly between the lowest and highest component LFLs; higher temperature always lowers LFL and raises UFL.

### Pattern 3. Combustible Dust $K_{\text{st}}$ and NFPA 68 Vent Sizing
- **Spot it:** 20-L sphere test data $(dP/dt)_{\max}$, $P_{\max}$, enclosure volume $V$, $P_{\text{stat}}$, and $P_{\text{red}}$.
- **3-Minute Steps:**
  1. Convert test volume to $\text{m}^3$ ($20\text{ L} = 0.020\text{ m}^3$, $V^{1/3} = 0.27144\text{ m}$) and compute $K_{\text{st}} = (dP/dt)_{\max} V^{1/3}$.
  2. Classify St 1 ($1$–$200$), St 2 ($201$–$300$), or St 3 ($> 300$).
  3. Plug bar-g pressures, $K_{\text{st}}$, and $V$ ($\text{m}^3$) into $A_{v0} = 10^{-4}(1 + 1.54 P_{\text{stat}}^{4/3}) K_{\text{st}} V^{3/4}\sqrt{P_{\max}/P_{\text{red}} - 1}$.
- **Traps & conventions:** Using $20$ instead of $0.020\text{ m}^3$ inflates $K_{\text{st}}$ by $10\times$; ensure $P_{\text{red}} < P_{\text{es}}$.
- **Sanity check:** A $20$–$30\text{ m}^3$ St 1 collector vented to $0.5\text{ bar-g}$ typically needs $0.5$–$1.2\text{ m}^2$ of vent area.

### Pattern 4. Hazardous Area Temperature Limits and Static Ignition Energy
- **Spot it:** Dust $T_{\text{cloud}}$ / $T_{\text{layer}}$, gas AIT, capacitance $C$ (pF), voltage $V$ (kV), or liquid conductivity $\sigma$ (pS/m).
- **3-Minute Steps:**
  1. For dusts, compute both $\frac{2}{3}T_{\text{cloud}}$ and $T_{\text{layer}} - 75\text{ K}$; select the lower value and pick a T-code strictly below it.
  2. For static sparks, convert $C$ to Farads ($\text{pF} = 10^{-12}\text{ F}$) and $V$ to Volts, compute $E = \frac{1}{2}CV^2$ (J), multiply by $1,000$ for mJ, and compare to MIE.
  3. For liquid relaxation, compute $\tau = \varepsilon_r \varepsilon_0 / \sigma$ with $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$.
- **Traps & conventions:** Confusing pico ($10^{-12}$) with nano ($10^{-9}$) shifts energy by $1,000\times$; picking T3 ($200\,{}^\circ\text{C}$) when the limit is $185\,{}^\circ\text{C}$ fails compliance.
- **Sanity check:** Human static sparks ($100$–$200\text{ pF}$, $5$–$10\text{ kV}$) land in the $1$–$10\text{ mJ}$ range.

---

## Appendix A. Formula sheet

| Category | Equation | Symbols & Units |
|---|---|---|
| **LOPA Event Frequency** | $f_M = f_{\text{IE}} \cdot P_{\text{cond}} \cdot \prod \text{PFD}_j$ | $f$ in $\text{yr}^{-1}$; $P_{\text{cond}}, \text{PFD}_j$ dimensionless |
| **Required SIF PFD & RRF** | $\text{PFD}_{\text{SIF,req}} = \dfrac{f_{\text{target}}}{f_{\text{inter}}}, \quad \text{RRF} = \dfrac{1}{\text{PFD}}$ | SIL 1: $10 < \text{RRF} \le 10^2$; SIL 2: $10^2$–$10^3$; SIL 3: $10^3$–$10^4$ |
| **Le Chatelier Mixing Rule** | $\text{LFL}_{\text{mix}} = \dfrac{1}{\sum (y_i / \text{LFL}_i)}$ | $y_i$ = fuel-only mole fraction ($\sum y_i = 1$); $\text{LFL}_i$ in vol% |
| **Temperature Scaling (Zabetakis)** | $\text{LFL}(T) = \text{LFL}_{25}[1 - 0.000784(T-25)]$<br>$\text{UFL}(T) = \text{UFL}_{25}[1 + 0.000721(T-25)]$ | $T$ in ${}^\circ\text{C}$ (hydrocarbons at $1\text{ atm}$) |
| **Pressure / Vacuum Purging** | $y_n = y_0\left(\dfrac{P_L}{P_H}\right)^n, \quad n = \dfrac{\ln(y_{\text{target}}/y_0)}{\ln(P_L/P_H)}$ | $P_L, P_H$ in **absolute** pressure; round $n$ up |
| **Sweep-Through Purging** | $Q_{\text{N}_2}\, t = V \ln\left(\dfrac{y_0}{y_{\text{target}}}\right)$ | $Q_{\text{N}_2}$ in $\text{m}^3\text{/min}$, $V$ in $\text{m}^3$, $t$ in min (ideal) |
| **Cube-Root Law ($K_{\text{st}}$)** | $K_{\text{st}} = \left(\dfrac{dP}{dt}\right)_{\max} V^{1/3}$ | $(dP/dt)_{\max}$ in $\text{bar/s}$, $V$ in $\text{m}^3$, $K_{\text{st}}$ in $\text{bar}\cdot\text{m/s}$ |
| **NFPA 68 Dust Vent Area ($L/D \le 2$)** | $A_{v0} = 10^{-4}\left(1 + 1.54\,P_{\text{stat}}^{4/3}\right) K_{\text{st}}\,V^{3/4}\sqrt{\dfrac{P_{\max}}{P_{\text{red}}} - 1}$ | $A_{v0}$ in $\text{m}^2$; $P$ in $\text{bar-g}$; $V$ in $\text{m}^3$; $K_{\text{st}}$ in $\text{bar}\cdot\text{m/s}$ |
| **Dust Surface Temp Limit** | $T_{\max} = \min\left(\dfrac{2}{3}T_{\text{cloud}},\; T_{\text{layer},5\text{mm}} - 75\text{ K}\right)$ | $T$ in ${}^\circ\text{C}$ (IEC 60079-14) |
| **Static Spark Energy** | $E = \dfrac{1}{2} C V^2$ | $C$ in F, $V$ in V, $E$ in J ($1\text{ J} = 10^3\text{ mJ}$) |
| **Charge Relaxation Time** | $\tau = \dfrac{\varepsilon_r \varepsilon_0}{\sigma}$ | $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$, $\sigma$ in $\text{S/m}$, $\tau$ in s |

---

## Appendix B. Board traps

1. **Confusing plant-wide inventory with process inventory under OSHA PSM:** Three separate, remote $4,000\text{ lb}$ ammonia units are not covered, whereas three $4,000\text{ lb}$ units tied together by process piping form one $12,000\text{ lb}$ covered process.
2. **Double-counting dependent barriers in LOPA:** A high-pressure alarm that reads the same transmitter as the failed BPCS controller is not an Independent Protection Layer and receives $\text{PFD} = 1.0$.
3. **Treating SIL 4 as a target in process plants:** In IEC 61511 practice, needing SIL 4 ($\text{RRF} > 10,000$) means the process design is unacceptable; reduce the hazard through Inherently Safer Design (ISD) instead.
4. **Mixing gauge and absolute pressure in purging cycles:** $P_L / P_H$ in $y_n = y_0(P_L/P_H)^n$ must use absolute pressures (bar abs or psia), never gauge pressure.
5. **Forgetting NFPA 69 LOC safety margins:** Purging only down to the exact published LOC leaves zero margin for analyzer drift or stratification; always subtract $2\%$ (continuous) or $4.5\%$ (non-continuous) when $\text{LOC}$ exceeds the rule threshold.
6. **Using air-included mole fractions in Le Chatelier's rule:** The fractions $y_i$ in $\text{LFL}_{\text{mix}} = 1 / \sum(y_i / \text{LFL}_i)$ must be normalized on a **fuel-only** basis ($\sum y_i = 1.0$).
7. **Vacuum purging an atmospheric storage tank:** Atmospheric API 650 tanks buckle under even mild vacuum ($2$–$5\text{ mbar}$); use sweep-through purging for non-vacuum-rated tanks.
8. **Using $V = 20$ instead of $0.020\text{ m}^3$ in the cube-root law:** $K_{\text{st}}$ requires volume in cubic meters, so $20\text{ L} = 0.020\text{ m}^3$ and $V^{1/3} = 0.27144\text{ m}$.
9. **Blowing down settled dust with compressed air:** Compressed-air cleaning lifts settled dust into an airborne cloud above MEC, supplying the missing side of the Dust Explosion Pentagon.
10. **Assuming a mixture below both LFL and MEC is safe:** Hybrid mixtures (combustible dust plus flammable vapor) can ignite below both individual lower limits and at much lower MIE.
11. **Equating Zone 2 with "no hazard":** Zone 2 (and Class I/II Division 2) still requires certified hazardous-location electrical equipment (`Ex ec`, `Ex nA`, `Ex dc`) and strict T-class compliance.
12. **Bonding without grounding (or grounding plastic):** Bonding equalizes potential between two metal containers; grounding drains charge to earth ($< 10\ \Omega$). Neither drains bulk static charge out of non-conductive plastics or low-conductivity hydrocarbons without relaxation time or antistatic additives.

---

## Appendix C. Source index

### Source mapping

| Source Reference | Pack Sections | Key Content Drawn |
|---|---|---|
| OSHA 29 CFR 1910.119 & Appendix A | Sec. 1.1, Ex. 1, App. B | 14 PSM elements, Appendix A threshold quantities, aggregation rule, recurring audit/PHA clocks |
| CCPS *Guidelines for Risk Based Process Safety* & *LOPA* | Sec. 1.2, 2.3, Ex. 2 | ISD 4 strategies, IPL onion, Swiss Cheese barrier criteria, LOPA equation and IPL PFD credits |
| IEC 61882:2016 (HAZOP) | Sec. 2.1, 2.2 | Study nodes, guide words, deviations, structured HAZOP worksheet |
| IEC 61511 / IEC 61508 (Functional Safety) | Sec. 2.3, Ex. 2, App. A | Low-demand SIL 1 to SIL 4 $\text{PFD}_{\text{avg}}$ and RRF bands |
| Crowl & Louvar *Chemical Process Safety* (4th ed.) | Sec. 3.1–3.4, 5.1, 6.2, Ex. 3, 4, 6 | LFL/UFL, Le Chatelier rule, Zabetakis temperature scaling, ternary flammability diagrams, purging equations, deflagration/detonation/BLEVE |
| NFPA 68 (Deflagration Venting) | Sec. 5.2, Ex. 5, App. A | Dust vent sizing equation ($A_{v0}$), $P_{\text{stat}}$, $P_{\text{red}}$, $P_{\text{es}}$ |
| NFPA 69 (Explosion Prevention Systems) | Sec. 3.4, 5.2, Ex. 4 | LOC safety margins (§7.7.2.5 / §7.7.2.8), HRD suppression, isolation flap valves and rotary airlocks |
| NFPA 660 (2025) & Eckhoff *Dust Explosions* | Sec. 4.1, 4.2, Ex. 5 | Dust Explosion Pentagon, $0.8\text{ mm}$ layer threshold, ASTM E1226 $K_{\text{st}}$, St classes, hybrid mixtures, DHA |
| NEC Art. 500/505/506 & IEC 60079 Series | Sec. 6.1, SC 7 | Class/Division vs. Zones 0/1/2 & 20/21/22, Gas/Dust groups, T1–T6 codes, dust $T_{\max}$ formula, Ex protection methods |
| NFPA 77 & API RP 2003 | Sec. 6.2, Ex. 6 | Static spark energy $E = \frac{1}{2}CV^2$, $< 10\ \Omega$ earth resistance, charge relaxation time $\tau$, submerged filling |
| Philippine DOLE OSHS, RA 11058, RA 9514 | Sec. 1.1, 5.1, 6.1 | Local regulatory context bridged to [[Fire protection & industrial safety]] and [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]] |

### Figure manifest

| Figure File (`.webp`) | Section | Type | Description & Data Basis |
|---|---|---|---|
| `psm-01-swiss-cheese-ipl.webp` | Sec. 1.2 | Generated diagram | Concentric 7-layer IPL onion paired with Reason's Swiss Cheese barrier alignment model (CCPS LOPA / Reason) |
| `psm-02-hazop-lopa-node.webp` | Sec. 2.2 | Generated diagram | High-pressure $\text{NH}_3$ receiver HAZOP study node P&ID schematic paired with Example 2 log-scale LOPA waterfall (IEC 61882 / IEC 61511) |
| `psm-03-flammability-ternary.webp` | Sec. 3.3 | Generated plot | Methane-$\text{O}_2$-$\text{N}_2$ ternary flammability diagram with Air Line, Stoichiometric Line, LOC nose ($12\%\ \text{O}_2$), and safe out-of-service $\text{N}_2$ purge path (Crowl & Louvar Ch. 6) |
| `psm-04-dust-pentagon-kst.webp` | Sec. 4.2 | Generated diagram + plot | Five-element Dust Explosion Pentagon paired with ASTM E1226 20-L sphere $P(t)$ curve illustrating $P_{\max} = 8.4\text{ bar-g}$ and $(dP/dt)_{\max}$ tangent slope |
| `psm-05-venting-suppression.webp` | Sec. 5.2 | Generated plot + schematic | Unvented vs. NFPA 68 vented vs. NFPA 69 HRD-suppressed pressure-time curves ($P_{\text{red}} < P_{\text{es}}$) paired with protected dust collector schematic |
| `psm-06-area-zones-static.webp` | Sec. 6.2 | Generated diagram + plot | IEC 60079 Zones 0/1/2 around a bonded/grounded solvent tank ($R < 10\ \Omega$) paired with log-scale bar chart comparing $4.80\text{ mJ}$ human spark energy to vapor/dust MIEs (NFPA 77) |
