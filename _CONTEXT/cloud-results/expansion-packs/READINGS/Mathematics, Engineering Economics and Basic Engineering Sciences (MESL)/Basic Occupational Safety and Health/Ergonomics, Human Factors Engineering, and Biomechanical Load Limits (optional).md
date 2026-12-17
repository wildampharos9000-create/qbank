---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Basic Occupational Safety and Health
topic: "Ergonomics, Human Factors Engineering, and Biomechanical Load Limits (optional)"
subtopic:
  - "Occupational biomechanics & manual material handling"
  - "Anthropometry, vibration exposure & human factors engineering"
concepts:
  - Ergonomic systems (human-machine-environment), WMSD load-tolerance margin, and primary ergonomic risk factors
  - Philippine ergonomics regulations (RA 11058, DOLE DO 184-17 prolonged sitting/standing rules, DO 237-22 telecommuting, PD 626 ECC)
  - 2D static biomechanical equilibrium of anatomical levers (Class 1, 2, 3) and single-equivalent-muscle L5/S1 spinal loading
  - NIOSH biomechanical spinal limits (3,400 N Action Limit, 6,400 N Maximum Permissible Limit) and 500 N anterior-posterior shear criterion
  - Revised NIOSH Lifting Equation (RNLE), Recommended Weight Limit (RWL), Lifting Index (LI), and multi-task Composite Lifting Index (CLI)
  - Postural screening tools (RULA 1-7 and REBA 1-15), engineering anthropometry percentiles (5th reach, 95th clearance, 5th-95th adjustability), and standing/seated workstation geometry
  - Hand-Arm Vibration (ISO 5349-1, HAVS) and Whole-Body Vibration (ISO 2631-1, 4-8 Hz resonance), daily exposure A(8), EU Directive 2002/44/EC limits, and Murrell metabolic rest allowance
  - Human information processing, Signal Detection Theory, Fitts's Law, Hick-Hyman Law, control-display compatibility, Rasmussen SRK taxonomy, and Poka-Yoke
sources:
  - "Chaffin, D. B., Andersson, G. B. J., & Martin, B. J., Occupational Biomechanics (4th ed., Wiley, 2006), Ch. 6-8 (pp. 140-265)"
  - "Waters, T. R., Putz-Anderson, V., & Garg, A., Applications Manual for the Revised NIOSH Lifting Equation (DHHS/NIOSH Pub. No. 94-110, 1994), pp. 1-65"
  - "Bridger, R. S., Introduction to Human Factors and Ergonomics (4th ed., CRC Press, 2018), Ch. 2-4, 10-12 (pp. 35-145, 380-470)"
  - "Sanders, M. S., & McCormick, E. J., Human Factors in Engineering and Design (7th ed., McGraw-Hill, 1993), Ch. 3, 10-13 (pp. 55-90, 295-430)"
  - "ISO 5349-1:2001 (Hand-Transmitted Vibration), ISO 2631-1:1997 (Whole-Body Vibration), ISO 11228-1:2021 (Manual Lifting), ISO 14738:2002 (Workstation Anthropometry), and EU Directive 2002/44/EC"
  - "McAtamney, L., & Corlett, E. N. (1993), RULA (Applied Ergonomics 24(2), pp. 91-99); Hignett, S., & McAtamney, L. (2000), REBA (Applied Ergonomics 31(2), pp. 201-205)"
  - "Republic Act No. 11058, DOLE Department Order No. 184-17 (Prolonged Sitting), DOLE Department Order No. 237-22 (Telecommuting), and PD 626 (ECC)"
status: unread
board-subject: MESL
semester: 4th Year - 2nd Semester
tags:
  - Ergonomics
  - Human-Factors-Engineering
  - Biomechanics
  - NIOSH-Lifting-Equation
  - Anthropometry
  - Vibration-Exposure
  - Basic-Occupational-Safety-and-Health
  - optional
needs:
  - "[[OSH legislation, HIRAC & industrial hygiene]]"
  - "[[Equilibrium of Rigid Bodies]]"
---

# Ergonomics, Human Factors Engineering, and Biomechanical Load Limits (optional)

> [!abstract] Overview
> - **Section 1 (Ergonomic systems, WMSDs, and Philippine OSH context):** Defines the human-machine-environment system, derives the load-tolerance fatigue model for Work-Related Musculoskeletal Disorders (WMSDs), catalogs common industrial injuries, and summarizes Philippine ergonomics issuances (DOLE DO 184-17, DO 237-22, and RA 11058).
> - **Section 2 (Occupational biomechanics and L5/S1 spinal loading):** Applies 2D static equilibrium from [[Equilibrium of Rigid Bodies]] to anatomical levers and the single-equivalent-muscle lumbar model to compute erector spinae tension ($F_m$), L5/S1 compression ($F_c$), and anterior shear ($F_s$) against NIOSH ($3{,}400\text{ N}$ / $6{,}400\text{ N}$) and Waterloo ($500\text{ N}$) criteria. Worked Examples 1 and 2 analyze stooped vs. squat lifting and elbow flexion.
> - **Section 3 (Manual material handling and the Revised NIOSH Lifting Equation):** Develops the Revised NIOSH Lifting Equation ($RWL$, six multipliers, $LI$, and multi-task $CLI$), pushing/pulling friction mechanics, and material-handling engineering controls. Worked Examples 3 and 4 evaluate single-task redesign and multi-task lifting cycles.
> - **Section 4 (Postural screening, anthropometry, and workstation design):** Compares RULA (1 to 7) and REBA (1 to 15), applies normal-distribution percentile sizing (5th reach, 95th clearance, 5th to 95th adjustability), and sets standing/seated bench heights and hand-tool grip geometry. Worked Example 5 sizes a maintenance hatch, emergency-stop reach, and adjustable assembly bench.
> - **Section 5 (Occupational vibration, metabolic workload, and fatigue recovery):** Computes daily Hand-Arm Vibration (ISO 5349-1) and Whole-Body Vibration (ISO 2631-1) exposure $A(8)$ against EU Directive 2002/44/EC action and limit values, and budgets shift recovery using Murrell's rest-allowance equation. Worked Example 6 audits a two-tool maintenance shift and hot-shop rest requirements.
> - **Section 6 (Human factors engineering, controls, displays, and human error):** Covers human information processing, Signal Detection Theory, Fitts's Law, the Hick-Hyman Law, control-display compatibility (Warrick's principle), Rasmussen's SRK error taxonomy, and Poka-Yoke. Worked Example 7 quantifies response-time reduction from an industrial control-panel redesign.
> - **Section 7, Solving Guide, and Appendices:** Seven folded self-checks, a 3-minute solving guide covering four quantitative calculation patterns, formula sheet (Appendix A), twelve board traps (Appendix B), and source mapping with figure inventory (Appendix C).

**Sources.** Biomechanical modeling and L5/S1 equilibrium follow D. B. Chaffin, G. B. J. Andersson, and B. J. Martin, *Occupational Biomechanics* (4th ed., Wiley, 2006, Ch. 6 to 8, pp. 140 to 265, cited as *Chaffin et al.*). Manual lifting equations and multiplier tables come from T. R. Waters, V. Putz-Anderson, and A. Garg, *Applications Manual for the Revised NIOSH Lifting Equation* (NIOSH Pub. No. 94-110, 1994, pp. 1 to 65, cited as *NIOSH 1994*) and ISO 11228-1:2021. Anthropometry, workstation geometry, vibration limits, and cognitive ergonomics draw from R. S. Bridger, *Introduction to Human Factors and Ergonomics* (4th ed., CRC Press, 2018, pp. 35 to 145 and 380 to 470, cited as *Bridger*), M. S. Sanders and E. J. McCormick, *Human Factors in Engineering and Design* (7th ed., McGraw-Hill, 1993, pp. 55 to 90 and 295 to 430, cited as *Sanders & McCormick*), ISO 5349-1:2001, ISO 2631-1:1997, ISO 14738:2002, and EU Directive 2002/44/EC. Postural screening follows McAtamney & Corlett (1993, pp. 91 to 99) for RULA and Hignett & McAtamney (2000, pp. 201 to 205) for REBA. Local regulatory context follows Republic Act No. 11058, DOLE Department Order No. 184-17, DOLE Department Order No. 237-22, and Presidential Decree No. 626.

**How to read this pack.** Section 1 frames ergonomic hazards and Philippine OSH compliance. Sections 2 and 3 are heavily quantitative mechanical applications (free-body equilibrium of the spine and joints, plus the Revised NIOSH Lifting Equation). Sections 4, 5, and 6 pair design standards (RULA/REBA, workstation heights, control-display compatibility) with compact calculations (anthropometric percentiles, vibration $A(8)$, Murrell rest allowances, Fitts's Law, and Hick-Hyman Law). Work through the physical mechanism before each equation and verify each step in Worked Examples 1 to 7.

**Assumed background.** Philippine OSH statutory architecture, HIRAC risk scoring, the five-tier Hierarchy of Controls, Reason's Swiss Cheese Model, and physical-agent industrial hygiene (noise, illumination, WBGT heat stress) live in [[OSH legislation, HIRAC & industrial hygiene]]. Two-dimensional free-body diagrams, moment equilibrium ($\sum \mathbf{F} = \mathbf{0}$, $\sum \mathbf{M}_O = \mathbf{0}$), and lever mechanics come from [[Equilibrium of Rigid Bodies]]. Normal-distribution $z$-scores come from [[Probability & statistics]].

---

## 1. Ergonomic systems, WMSD mechanisms, and Philippine OSH context

### 1.1 Fitting the job to the worker: the human-machine-environment system

Industrial machinery, assembly benches, and plant control rooms operate inside a closed loop containing a human operator, physical hardware, and the surrounding shop environment. When a pump valve sits two meters above a catwalk or an inspection table forces a technician to hunch forward for eight hours, the worker compensates with awkward posture and excessive muscle force until soft tissue fails. **Ergonomics** (from Greek *ergon*, work, and *nomos*, natural laws) and **human factors engineering** treat the human operator as a bounded mechanical and cognitive subsystem whose dimensions, joint strengths, and reaction speeds govern equipment design *(Bridger pp. 35 to 42; Sanders & McCormick pp. 4 to 8)*.

> [!info] Ergonomics (Human Factors Engineering)
> **Ergonomics** is the engineering discipline that designs tools, machines, workstations, tasks, and work environments to fit human anatomical, physiological, biomechanical, and cognitive capabilities and limitations.
>
> Rather than forcing workers to adapt to poorly proportioned hardware ("fitting the worker to the job"), ergonomic engineering redesigns the task and interface to prevent injury, reduce fatigue, and cut human error. *(Sanders & McCormick pp. 4 to 6; Bridger p. 36)*

> [!tip] Quick fact
> In the six-class hazard taxonomy from [[OSH legislation, HIRAC & industrial hygiene]], **ergonomic hazards** sit alongside physical, chemical, biological, safety, and psychosocial hazards. Engineering controls (mechanical hoists, scissor lifts, adjustable benches, neutral-wrist tools) outrank administrative controls (job rotation, stretch breaks) in the Hierarchy of Controls.

### 1.2 Biomechanical load-tolerance model and Work-Related Musculoskeletal Disorders

A single excessive lift can rupture an intervertebral disc immediately (acute trauma), yet most industrial ergonomic injuries develop gradually from sub-maximal loads repeated hundreds of times per shift. Every tendon, ligament, muscle fiber, and vertebral endplate has a **tissue tolerance** that declines when micro-damage accumulates faster than blood flow and cellular repair can restore it. Once repetitive task loading crosses the falling tolerance curve, the safety margin drops to zero and a **Work-Related Musculoskeletal Disorder (WMSD)** begins *(Chaffin et al. pp. 142 to 148; Bridger pp. 112 to 118)*.

![[bosh-ergo-01-wmsd-load-tolerance-cycle.webp|480]]
*Biomechanical load-tolerance margin under repetitive loading: inadequate recovery lowers tissue tolerance until routine task peaks cross into the WMSD injury zone. Adapted from Chaffin et al. Ch. 6 (pp. 144 to 146).*

Five primary physical risk factors drive the rate at which tissue tolerance degrades *(NIOSH 1994 pp. 2 to 5; Bridger pp. 118 to 124)*:

1. **High force:** heavy lifting, tight pinch grips, or high-torque wrenching that recruit high muscle tension and compress joint cartilage.
2. **Awkward posture:** working far from neutral joint angles (stooped trunk, overhead arms, flexed or ulnar-deviated wrists), which cuts mechanical advantage and pinches tendons against bone.
3. **High repetition:** performing the same joint motion every few seconds (cycle time under $30\text{ s}$, or over $50\%$ of the cycle in the same motion). This leaves no time for metabolic recovery.
4. **Static loading:** holding a fixed posture (standing still at a lathe, holding a workpiece overhead) that clamps capillaries shut, cuts off oxygen supply, and traps lactic acid in the muscle.
5. **Contact stress and vibration:** resting soft tissue against sharp bench edges or gripping vibrating power tools, which damages peripheral nerves and blood vessels.

| WMSD Condition | Primary Anatomical Site | Mechanical Cause | Common Industrial Task |
|---|---|---|---|
| **Carpal Tunnel Syndrome (CTS)** | Median nerve in wrist carpal tunnel | Flexed/extended wrist plus high pinch force and repetition | Wire harnessing, assembly screwdriving, intensive typing |
| **Tendinitis / Tenosynovitis** | Tendons and synovial sheaths (wrist, shoulder) | Repetitive friction of tendon sliding over bone under tension | Trigger-finger power tools, repetitive packing |
| **Lateral Epicondylitis (Tennis Elbow)** | Forearm extensor origin at outer elbow | Repeated forearm rotation (pronation/supination) with grip force | Manual wrenching, heavy valve turning, hammering |
| **Rotator Cuff Impingement** | Supraspinatus tendon under acromion | Sustained arm elevation above shoulder level ($> 60^\circ\text{ to }90^\circ$) | Overhead welding, ceiling duct installation, high shelving |
| **Lumbar Disc Herniation** | L4/L5 and L5/S1 intervertebral discs | High compressive and shear force during stooped or twisted lifting | Manual palletizing, lifting motors or bags from floor level |
| **Hand-Arm Vibration Syndrome (HAVS)** | Digital arteries and sensory nerves | Sustained exposure to $8\text{ to }1{,}000\text{ Hz}$ tool vibration | Chipping hammers, pneumatic impact wrenches, angle grinders |

> [!tip] Quick fact
> **Static muscle contraction** restricts intramuscular blood flow once tension exceeds roughly $15\%\text{ to }20\%$ of Maximum Voluntary Contraction (MVC) and completely occludes capillary flow near $50\%\text{ to }60\%$ MVC *(Bridger p. 115)*. Dynamic movement with short rest pauses allows muscle pumping to restore blood flow.

### 1.3 Philippine OSH regulations covering ergonomics

Philippine law treats ergonomic hazards as part of the employer's general duty to provide a safe and healthful workplace under **Republic Act No. 11058** and **DOLE Department Order No. 198-18**, reinforced by targeted Department Orders *(RA 11058 Sec. 4; DOLE DO 184-17; DOLE DO 237-22)*:

- **DOLE Department Order No. 184-17** (*Safety and Health Measures for Workers Who, by the Nature of Their Work, Have to Spend Long Hours Sitting*): requires employers to grant **regular 5-minute breaks every 2 hours** of sitting, interrupt sedentary periods with standing or walking, provide properly designed or sit-stand workstations, conduct ergonomic awareness training, and implement medical surveillance for at-risk workers.
- **DOLE Department Order No. 178-17** (*Safety and Health Measures for Workers Who, by the Nature of Their Work, Have to Stand at Work*): applies to retail, assembly-line, and plant floor workers who stand continuously; requires **anti-fatigue matting**, regular rest periods, accessible seating during breaks or lull periods, and well-fitting low-heeled footwear.
- **DOLE Department Order No. 237-22** (Revised IRR of the Telecommuting Act, RA 11165): extends OSH standards and ergonomic workstation provisions to authorized remote and work-from-home arrangements.
- **Presidential Decree No. 626 (Employees' Compensation Program):** compensable work-related musculoskeletal diseases require documented occupational causation, exposure duration, and workstation hazard records (linking directly to the ECP claims process in [[OSH legislation, HIRAC & industrial hygiene]]).

---

## 2. Occupational biomechanics and static L5/S1 spinal loading

### 2.1 Anatomical levers and why internal joint forces dwarf external loads

Bones act as rigid links, joints act as pin fulcrums, and skeletal muscles act as tension cables pulling across joints. Because every link in a static posture must satisfy $\sum F_x = 0$, $\sum F_y = 0$, and $\sum M_O = 0$ from [[Equilibrium of Rigid Bodies]], the human body obeys the exact same statics equations as a crane boom or truss *(Chaffin et al. pp. 148 to 155)*.

Most human limbs operate as **Class 3 levers**: the fulcrum (joint) sits at one end, the muscle inserts very close to the joint (short internal moment arm $d_m$), and the external load acts far away at the hand or torso center of mass (long external moment arm $d_L$). This geometry gives the body speed and wide range of motion at the hand, but it creates a severe **mechanical disadvantage** ($d_m / d_L \ll 1$). To hold a modest load in equilibrium, the muscle must pull with $5\text{ to }15$ times the external weight, and that huge internal muscle tension compresses the joint cartilage directly.

| Lever Class | Arrangement (Fulcrum F, Effort E, Load L) | Mechanical Advantage ($d_E / d_L$) | Anatomical Example |
|---|---|---|---|
| **Class 1** | E -- F -- L (fulcrum in the middle) | Can be $< 1$, $= 1$, or $> 1$ | Head balanced on atlanto-occipital joint (neck extensors vs. face weight) |
| **Class 2** | F -- L -- E (load in the middle) | Always $> 1$ (force multiplier) | Standing on tiptoes (ball of foot = F, body weight = L, Achilles tendon = E) |
| **Class 3** | F -- E -- L (effort in the middle) | Always $< 1$ (speed/range multiplier) | Elbow flexion (biceps) and lumbar extension (erector spinae at L5/S1) |

> [!tip] Quick fact
> In a Class 3 musculoskeletal lever, the joint reaction force $R$ is roughly equal to the internal muscle force $F_m$ minus or plus the external weight. Because $d_m$ is typically $3\text{ to }5\text{ cm}$ while $d_L$ is $30\text{ to }60\text{ cm}$, holding a $10\text{ kg}$ ($98.1\text{ N}$) load can generate over $700\text{ to }1{,}500\text{ N}$ inside the joint *(Chaffin et al. pp. 152 to 156)*.

### 2.2 Single-equivalent-muscle lumbar model at the L5/S1 disc

When a worker bends forward to lift a part, the lowest mobile spinal joint (**lumbosacral disc, L5/S1**) carries the largest bending moment because it sits at the base of the torso lever. In the standard **2D sagittal-plane static biomechanical model** (*Chaffin et al. pp. 166 to 176*), we pass a section cut right through the L5/S1 disc and isolate the entire upper body (head, neck, trunk, arms) plus the held load as a single rigid free body.

![[bosh-ergo-02-l5s1-biomechanical-fbd.webp|480]]
*2D sagittal-plane free-body diagram of the upper body cut at the L5/S1 intervertebral disc, showing upper-body weight $W_{\text{ub}}$, load weight $W_L$, erector spinae tension $F_m$ at moment arm $d_m \approx 5\text{ cm}$, disc inclination $\theta$, and resolved compressive ($F_c$) and shear ($F_s$) reactions. Adapted from Chaffin et al. Ch. 6 (pp. 168 to 172).*

Three external and internal force groups act on this isolated upper-body free body:
- **Upper-body weight $W_{\text{ub}}$** (approximately $50\%$ of total body weight $W_{\text{body}}$ for head, trunk, and arms combined) acting vertically downward at horizontal moment arm $d_{\text{ub}}$ from L5/S1.
- **External load weight $W_L = m_L g$** acting vertically downward at horizontal moment arm $d_L$ from L5/S1.
- **Erector spinae muscle tension $F_m$** pulling parallel to the spine axis at a posterior moment arm $d_m \approx 5.0\text{ cm}$ ($0.05\text{ m}$) behind the L5/S1 fulcrum.
- **L5/S1 disc reactions:** compressive force $F_c$ perpendicular to the disc face (aligned with the spine axis) and anterior-posterior shear force $F_s$ parallel to the disc face.

Taking moments about the L5/S1 fulcrum ($\sum M_{\text{L5/S1}} = 0$, neglecting intra-abdominal pressure conservatively) gives the required erector spinae tension directly:

$$F_m \cdot d_m = W_{\text{ub}} \cdot d_{\text{ub}} + W_L \cdot d_L \implies F_m = \frac{W_{\text{ub}} d_{\text{ub}} + W_L d_L}{d_m}$$

Resolving forces along the spinal axis (perpendicular to the L5/S1 disc, inclined at angle $\theta$ from vertical) and parallel to the disc plane gives the **compressive force** $F_c$ and **anterior shear force** $F_s$:

$$F_c = F_m + (W_{\text{ub}} + W_L)\cos\theta$$

$$F_s = (W_{\text{ub}} + W_L)\sin\theta$$

> [!info] Biomechanical Spinal Load Limits (L5/S1)
> Cadaver vertebral-endplate failure testing and epidemiological studies established three benchmark limits at the L5/S1 disc *(NIOSH 1981; Waters et al. 1993; Chaffin et al. pp. 173 to 178; McGill et al. 1998)*:
>
> - **NIOSH Back Compression Design Limit / Action Limit (AL):** $F_c = 3{,}400\text{ N}$ ($\approx 764\text{ lbf}$). Tasks below $3{,}400\text{ N}$ are considered safe for the majority of healthy workers; exceeding $3{,}400\text{ N}$ roughly triples low-back injury risk.
> - **NIOSH Maximum Permissible Limit (MPL):** $F_c = 6{,}400\text{ N}$ ($\approx 1{,}439\text{ lbf}$). Above $6{,}400\text{ N}$, vertebral endplate microfractures occur even in healthy young adults; engineering redesign is mandatory.
> - **Anterior-Posterior Shear Limit (Waterloo / McGill):** $F_s = 500\text{ N}$ conservative action limit ($1{,}000\text{ N}$ upper limit for occasional loading).

> [!tip] Quick fact
> Look at the $F_c$ equation: $F_m$ is divided by $d_m = 0.05\text{ m}$, which multiplies every newton-meter of external bending moment by **$20\text{ N}$** of compressive load. Holding an $18\text{ kg}$ part $30\text{ cm}$ farther forward adds $53\text{ N}\cdot\text{m}$ of moment, which adds over $1{,}060\text{ N}$ of spinal compression without adding a single gram to the part.

> [!example] Worked Example 1. Static L5/S1 Loading: Stooped Lift vs. Close Squat Lift
> A $70\text{ kg}$ mechanical technician lifts an $18\text{ kg}$ electric motor housing. Upper-body weight is $50\%$ of body weight and the erector spinae moment arm is $d_m = 5.0\text{ cm}$. Compare the L5/S1 erector spinae force ($F_m$), compressive force ($F_c$), and anterior shear force ($F_s$) for two postures:
> - **Case A (Stooped lift):** $\theta = 50^\circ$, $d_{\text{ub}} = 20\text{ cm}$, $d_L = 55\text{ cm}$.
> - **Case B (Close squat lift):** $\theta = 25^\circ$, $d_{\text{ub}} = 12\text{ cm}$, $d_L = 25\text{ cm}$.
>
> **Basis:** 2D static sagittal-plane equilibrium at L5/S1 (*Chaffin et al. Ch. 6*), $g = 9.81\text{ m/s}^2$, intra-abdominal pressure neglected conservatively.
>
> **Step 1. Compute upper-body and load weights.**
> $$W_{\text{ub}} = 0.50 \times (70\text{ kg})(9.81\text{ m/s}^2) = 343.35\text{ N}$$
> $$W_L = (18\text{ kg})(9.81\text{ m/s}^2) = 176.58\text{ N}$$
> $$W_{\text{ub}} + W_L = 343.35\text{ N} + 176.58\text{ N} = 519.93\text{ N}$$
>
> **Step 2. Case A (Stooped lift: $\theta = 50^\circ$, $d_{\text{ub}} = 0.20\text{ m}$, $d_L = 0.55\text{ m}$).**
> $$M_{\text{ext,A}} = (343.35\text{ N})(0.20\text{ m}) + (176.58\text{ N})(0.55\text{ m}) = 68.67 + 97.12 = 165.79\text{ N}\cdot\text{m}$$
> $$F_{m,\text{A}} = \frac{165.79\text{ N}\cdot\text{m}}{0.05\text{ m}} = 3{,}315.8\text{ N}$$
> $$F_{c,\text{A}} = 3{,}315.8\text{ N} + (519.93\text{ N})\cos 50^\circ = 3{,}315.8 + 334.2 = 3{,}650.0\text{ N}$$
> $$F_{s,\text{A}} = (519.93\text{ N})\sin 50^\circ = 398.3\text{ N}$$
>
> **Step 3. Case B (Close squat lift: $\theta = 25^\circ$, $d_{\text{ub}} = 0.12\text{ m}$, $d_L = 0.25\text{ m}$).**
> $$M_{\text{ext,B}} = (343.35\text{ N})(0.12\text{ m}) + (176.58\text{ N})(0.25\text{ m}) = 41.20 + 44.15 = 85.35\text{ N}\cdot\text{m}$$
> $$F_{m,\text{B}} = \frac{85.35\text{ N}\cdot\text{m}}{0.05\text{ m}} = 1{,}706.9\text{ N}$$
> $$F_{c,\text{B}} = 1{,}706.9\text{ N} + (519.93\text{ N})\cos 25^\circ = 1{,}706.9 + 471.2 = 2{,}178.2\text{ N}$$
> $$F_{s,\text{B}} = (519.93\text{ N})\sin 25^\circ = 219.7\text{ N}$$
>
> **Step 4. Evaluate against NIOSH and Waterloo criteria.**
> - Case A: $F_{c,\text{A}} = 3{,}650.0\text{ N} > 3{,}400\text{ N}$ (exceeds NIOSH Action Limit; hazardous). $F_{s,\text{A}} = 398.3\text{ N} < 500\text{ N}$.
> - Case B: $F_{c,\text{B}} = 2{,}178.2\text{ N} < 3{,}400\text{ N}$ (safe; $40.3\%$ reduction in spinal compression purely by keeping the load close and upright). $F_{s,\text{B}} = 219.7\text{ N} < 500\text{ N}$.
>
> > [!success] Answer
> > **Case A (Stooped):** $F_m = 3{,}316\text{ N}$, $F_c = 3{,}650\text{ N}$ (exceeds $3{,}400\text{ N}$ NIOSH AL), $F_s = 398\text{ N}$.
> > **Case B (Close squat):** $F_m = 1{,}707\text{ N}$, $F_c = 2{,}178\text{ N}$ (safe, below $3{,}400\text{ N}$), $F_s = 220\text{ N}$.

> [!example] Worked Example 2. Class 3 Forearm Lever (Elbow Flexion Equilibrium)
> A maintenance fitter holds an $8.0\text{ kg}$ industrial valve actuator in one hand with the forearm horizontal ($90^\circ$ elbow flexion). The forearm-hand segment has a mass of $1.6\text{ kg}$ with its center of gravity at $16\text{ cm}$ from the elbow joint, the actuator sits at $34\text{ cm}$ from the elbow, and the biceps tendon pulls vertically upward at $4.5\text{ cm}$ in front of the elbow fulcrum. Find the biceps tension $F_B$, the elbow joint reaction $R_E$, and the lever mechanical advantage.
>
> **Basis:** 2D static equilibrium of a horizontal rigid link (*Chaffin et al. Ch. 6*; [[Equilibrium of Rigid Bodies]]), $g = 9.81\text{ m/s}^2$.
>
> **Step 1. Compute weights.**
> $$W_{\text{fa}} = (1.6\text{ kg})(9.81\text{ m/s}^2) = 15.70\text{ N}$$
> $$W_{\text{val}} = (8.0\text{ kg})(9.81\text{ m/s}^2) = 78.48\text{ N}$$
>
> **Step 2. Sum moments about the elbow fulcrum ($\sum M_E = 0$, counterclockwise positive).**
> $$F_B (0.045\text{ m}) - (15.70\text{ N})(0.16\text{ m}) - (78.48\text{ N})(0.34\text{ m}) = 0$$
> $$M_{\text{ext}} = 2.512 + 26.683 = 29.195\text{ N}\cdot\text{m}$$
> $$F_B = \frac{29.195\text{ N}\cdot\text{m}}{0.045\text{ m}} = 648.8\text{ N}\text{ (upward)}$$
>
> **Step 3. Sum vertical forces ($\sum F_y = 0$) to find the elbow joint reaction $R_E$.**
> $$F_B - R_E - W_{\text{fa}} - W_{\text{val}} = 0 \implies R_E = 648.8 - 15.70 - 78.48 = 554.6\text{ N}\text{ (downward on ulna)}$$
>
> **Step 4. Mechanical advantage.**
> $$MA = \frac{d_b}{d_{\text{val}}} = \frac{4.5\text{ cm}}{34\text{ cm}} = 0.1324 \quad (\text{ratio } 1 : 7.56)$$
>
> > [!success] Answer
> > Biceps tension $F_B = 648.8\text{ N}$ upward; elbow joint reaction $R_E = 554.6\text{ N}$ downward; mechanical advantage $MA = 0.132$ ($1 : 7.56$). Holding $78.5\text{ N}$ requires over $8.2\times$ that force in the biceps tendon.

---

## 3. Manual material handling (MMH) and the Revised NIOSH Lifting Equation

### 3.1 Three criteria behind manual lifting limits

Manual Material Handling (MMH) covers lifting, lowering, pushing, pulling, and carrying loads by hand. Static biomechanics alone cannot govern an 8-hour shift because a light box lifted 12 times per minute will exhaust the cardiovascular system long before it crushes a vertebral endplate. The **1991/1994 Revised NIOSH Lifting Equation (RNLE)** integrates three independent scientific criteria *(Waters et al. 1993; NIOSH 1994 pp. 3 to 6)*:

1. **Biomechanical criterion:** limits L5/S1 disc compression to $3{,}400\text{ N}$ (protects against acute and cumulative low-back disc injury during heavy, infrequent lifts).
2. **Physiological criterion:** limits whole-body metabolic energy expenditure to $2.2\text{ to }4.7\text{ kcal/min}$ depending on shift duration and lifting height (protects against aerobic fatigue during repetitive lifts).
3. **Psychophysical criterion:** sets the maximum acceptable weight of lift so that at least $75\%$ of female workers and $99\%$ of male workers can perform the task without overexertion (based on Liberty Mutual / Snook & Ciriello psychophysical tables).

### 3.2 The Revised NIOSH Lifting Equation (RNLE)

The RNLE starts with an ideal **Load Constant ($LC = 23\text{ kg}$ or $51\text{ lb}$)** representing the maximum safe load under ideal two-handed conditions (hands $25\text{ cm}$ from the ankle midpoint, $75\text{ cm}$ knuckle height, travel $\le 25\text{ cm}$, zero twist, infrequent lifting, good handles) and multiplies it by six geometric, temporal, and grip reduction factors, each bounded between $0$ and $1$ *(NIOSH 1994 pp. 11 to 32; ISO 11228-1)*:

$$RWL = LC \times HM \times VM \times DM \times AM \times FM \times CM$$

$$LI = \frac{L}{RWL}$$

where $RWL$ is the **Recommended Weight Limit** ($\text{kg}$ or $\text{lb}$), $L$ is the actual load weight lifted, and $LI$ is the dimensionless **Lifting Index**.

| Multiplier | Metric Formula ($H, V, D$ in $\text{cm}$; $A$ in deg) | US Customary ($H, V, D$ in $\text{in.}$) | Ideal Value ($= 1.00$) | Cutoff ($= 0.00$) |
|---|---|---|---|---|
| **Horizontal ($HM$)** | $25 / H$ | $10 / H$ | $H \le 25\text{ cm}$ ($10\text{ in.}$) | $H > 63\text{ cm}$ ($25\text{ in.}$) |
| **Vertical ($VM$)** | $1 - 0.003|V - 75|$ | $1 - 0.0075|V - 30|$ | $V = 75\text{ cm}$ ($30\text{ in.}$) | $V > 175\text{ cm}$ ($70\text{ in.}$) |
| **Distance ($DM$)** | $0.82 + 4.5 / D$ | $0.82 + 1.8 / D$ | $D \le 25\text{ cm}$ ($10\text{ in.}$) | $D > 175\text{ cm}$ ($70\text{ in.}$) |
| **Asymmetric ($AM$)** | $1 - 0.0032 A$ | $1 - 0.0032 A$ | $A = 0^\circ$ (no twist) | $A > 135^\circ$ |
| **Frequency ($FM$)** | Table lookup ($F$, duration, $V$) | Table lookup | $F \le 0.2\text{ lifts/min}$, $\le 1\text{ h}$ | $F > 15\text{ lifts/min}$ (or lower for long shifts) |
| **Coupling ($CM$)** | Table lookup (Good/Fair/Poor, $V$) | Table lookup | Good handles | Never $0$ (min $0.90$) |

![[bosh-ergo-03-niosh-geometry-multipliers.webp|480]]
*Sensitivity of the geometric NIOSH multipliers: horizontal reach $HM = 25/H$ drops nonlinearly to $0.50$ at $H = 50\text{ cm}$, so reach reduction is the highest-impact ergonomic redesign. Plotted from NIOSH (1994) equations (pp. 12 to 21).*

#### Condensed Frequency Multiplier ($FM$) and Coupling Multiplier ($CM$) Lookup Tables *(NIOSH 1994 pp. 24 to 29)*

| Frequency $F$ ($\text{lifts/min}$) | Short ($\le 1\text{ h}$), $V < 75\text{ cm}$ | Short ($\le 1\text{ h}$), $V \ge 75\text{ cm}$ | Moderate ($1\text{ to }2\text{ h}$), $V < 75\text{ cm}$ | Moderate ($1\text{ to }2\text{ h}$), $V \ge 75\text{ cm}$ | Long ($2\text{ to }8\text{ h}$), $V < 75\text{ cm}$ | Long ($2\text{ to }8\text{ h}$), $V \ge 75\text{ cm}$ |
|---|---|---|---|---|---|---|
| $\le 0.2$ | $1.00$ | $1.00$ | $0.95$ | $0.95$ | $0.85$ | $0.85$ |
| $0.5$ | $0.97$ | $0.97$ | $0.92$ | $0.92$ | $0.81$ | $0.81$ |
| $1$ | $0.94$ | $0.94$ | $0.88$ | $0.88$ | $0.75$ | $0.75$ |
| $2$ | $0.91$ | $0.91$ | $0.84$ | $0.84$ | $0.65$ | $0.65$ |
| $3$ | $0.88$ | $0.88$ | $0.79$ | $0.79$ | $0.55$ | $0.55$ |
| $4$ | $0.84$ | $0.84$ | $0.72$ | $0.72$ | $0.45$ | $0.45$ |
| $6$ | $0.75$ | $0.75$ | $0.50$ | $0.50$ | $0.27$ | $0.27$ |
| $9$ | $0.52$ | $0.52$ | $0.30$ | $0.30$ | $0.00$ | $0.00$ |
| $12$ | $0.37$ | $0.37$ | $0.00$ | $0.00$ | $0.00$ | $0.00$ |

| Coupling Quality | Description | $CM$ ($V < 75\text{ cm}$) | $CM$ ($V \ge 75\text{ cm}$) |
|---|---|---|---|
| **Good** | Optimal handles or cutouts allowing full power-grip wrap | $1.00$ | $1.00$ |
| **Fair** | Optimal container without handles (fingers flexed $90^\circ$ under box) | $0.95$ | $1.00$ |
| **Poor** | Bulky, slippery, irregular, or sharp-edged load | $0.90$ | $0.90$ |

> [!info] Lifting Index ($LI$) Risk Interpretation and Significant Control Rule
> - **$LI \le 1.0$:** Low risk; acceptable for nearly all healthy workers.
> - **$1.0 < LI \le 3.0$:** Elevated risk; task redesign (reduce $H$, raise $V$, add mechanical assist) is recommended to bring $LI \le 1.0$.
> - **$LI > 3.0$:** High risk; many workers will experience low-back injury; immediate engineering intervention required.
> - **Significant control rule:** When a worker must carefully guide or decelerate the load at the destination (placing a precision part into a fixture), compute $RWL$ at **both origin and destination** and govern the task by the **smaller $RWL$** (larger $LI$). *(NIOSH 1994 pp. 31 to 35)*

> [!tip] Quick fact
> The RNLE applies only to **two-handed, smooth, stable-footing lifts** in non-extreme temperatures. Do not apply it to one-handed lifts, seated lifts, high-speed jerking, pushing/pulling, or carrying. Also note the local vs. NIOSH convention split: Philippine BOSH SO2 training manuals often cite a simplified **$25\text{ kg}$** unassisted lifting guideline (aligned with ISO 11228-1 reference mass for ideal conditions), whereas the Revised NIOSH Lifting Equation uses **$LC = 23\text{ kg}$ ($51\text{ lb}$)**.

For **multi-task lifting** (where a worker lifts different weights or geometries across $k$ subtasks), NIOSH defines the **Composite Lifting Index ($CLI$)** so that fatigue accumulates properly across tasks without simply adding individual $LI$ values *(NIOSH 1994 pp. 42 to 48)*:

1. Compute the **Frequency-Independent RWL** ($FIRWL_i = LC \cdot HM_i \cdot VM_i \cdot DM_i \cdot AM_i \cdot CM_i$) and $FILI_i = L_i / FIRWL_i$ for each subtask.
2. Compute the **Single-Task RWL** ($STRWL_i = FIRWL_i \cdot FM_i$) and $STLI_i = L_i / STRWL_i$, then sort tasks from **highest $STLI$ to lowest $STLI$** (Task 1 is the most stressful).
3. Compute $CLI$ by adding the incremental frequency penalty of each additional subtask:

$$CLI = STLI_1 + \sum_{i=2}^{k} FILI_i \left( \frac{1}{FM_{1,2,\dots,i}} - \frac{1}{FM_{1,2,\dots,i-1}} \right)$$

### 3.3 Pushing, pulling, and engineering redesigns

When rolling a pallet jack or pushing a cart, the biomechanical demand splits into **initial force** (overcoming static friction $\mu_s$ plus inertia to start motion) and **sustained force** (overcoming rolling resistance $\mu_r$ to maintain motion). Applying horizontal force at **knuckle-to-elbow height** ($\approx 90\text{ to }110\text{ cm}$) aligns the push vector with the body's center of mass and minimizes lumbar bending moment. **Pushing is strongly preferred over pulling** because pushing uses body weight in the direction of travel, preserves forward visibility, and avoids awkward twisted-shoulder postures. Liberty Mutual / Snook & Ciriello psychophysical tables specify maximum acceptable initial and sustained push/pull forces by handle height, distance, and frequency *(Bridger pp. 132 to 138)*.

> [!example] Worked Example 3. Revised NIOSH Lifting Equation Audit and Redesign
> A warehouse worker lifts $12.0\text{ kg}$ cartons of pump gaskets from a floor pallet onto a conveyor belt at $F = 2\text{ lifts/min}$ over an 8-hour shift (long duration). Careful placement onto the conveyor rail requires significant control at the destination.
> - **Origin (pallet):** $H = 48\text{ cm}$, $V = 25\text{ cm}$, $D = 60\text{ cm}$, $A = 45^\circ$, Fair coupling.
> - **Destination (conveyor):** $H = 40\text{ cm}$, $V = 85\text{ cm}$, $D = 60\text{ cm}$, $A = 0^\circ$, Fair coupling.
>
> **(a)** Compute $RWL$ and $LI$ at both origin and destination to identify the governing risk.
> **(b)** Re-evaluate the origin after installing a scissor-lift turntable and boxes with hand cutouts ($H = 30\text{ cm}$, $V = 70\text{ cm}$, $D = 15\text{ cm}$, $A = 0^\circ$, Good coupling, same $F = 2\text{ lifts/min}$ long duration).
>
> **Basis:** Revised NIOSH Lifting Equation (*NIOSH 1994 pp. 11 to 35*), $LC = 23\text{ kg}$.
>
> **Step 1. Origin multipliers and $RWL_{\text{orig}}$.**
> $$HM = \frac{25}{48} = 0.5208$$
> $$VM = 1 - 0.003|25 - 75| = 1 - 0.150 = 0.8500$$
> $$DM = 0.82 + \frac{4.5}{60} = 0.82 + 0.075 = 0.8950$$
> $$AM = 1 - 0.0032(45^\circ) = 0.8560$$
> From tables ($F = 2\text{ lifts/min}$, Long $2\text{ to }8\text{ h}$, $V < 75\text{ cm}$): $FM = 0.65$; Fair coupling at $V < 75\text{ cm}$: $CM = 0.95$.
> $$RWL_{\text{orig}} = 23(0.5208)(0.8500)(0.8950)(0.8560)(0.65)(0.95) = 4.82\text{ kg}$$
> $$LI_{\text{orig}} = \frac{12.0\text{ kg}}{4.82\text{ kg}} = 2.49$$
>
> **Step 2. Destination multipliers and $RWL_{\text{dest}}$.**
> $$HM = \frac{25}{40} = 0.6250, \quad VM = 1 - 0.003|85 - 75| = 0.9700, \quad DM = 0.8950, \quad AM = 1.000$$
> From tables ($F = 2\text{ lifts/min}$, Long, $V \ge 75\text{ cm}$): $FM = 0.65$; Fair coupling at $V \ge 75\text{ cm}$: $CM = 1.00$.
> $$RWL_{\text{dest}} = 23(0.6250)(0.9700)(0.8950)(1.000)(0.65)(1.00) = 8.11\text{ kg}$$
> $$LI_{\text{dest}} = \frac{12.0\text{ kg}}{8.11\text{ kg}} = 1.48$$
> Origin governs ($RWL = 4.82\text{ kg}$, $LI = 2.49 > 1.0$). The two worst penalties are horizontal reach ($HM = 0.521$) and frequency ($FM = 0.65$).
>
> **Step 3. Redesigned origin with scissor-lift turntable and cutouts.**
> $$HM = \frac{25}{30} = 0.8333, \quad VM = 1 - 0.003|70 - 75| = 0.9850$$
> Because $D = 15\text{ cm} \le 25\text{ cm}$, $DM = 1.000$. Also $A = 0^\circ \implies AM = 1.000$, $FM = 0.65$, and Good coupling gives $CM = 1.00$.
> $$RWL_{\text{new}} = 23(0.8333)(0.9850)(1.000)(1.000)(0.65)(1.00) = 12.27\text{ kg}$$
> $$LI_{\text{new}} = \frac{12.0\text{ kg}}{12.27\text{ kg}} = 0.98 \le 1.0$$
>
> > [!success] Answer
> > **(a)** Current task is governed by the origin: $RWL_{\text{orig}} = 4.82\text{ kg}$, $LI_{\text{orig}} = 2.49$ (elevated risk; destination $RWL = 8.11\text{ kg}$, $LI = 1.48$).
> > **(b)** After installing the scissor-lift turntable and hand cutouts, $RWL_{\text{new}} = 12.27\text{ kg}$ and $LI_{\text{new}} = 0.98 \le 1.0$ (acceptable risk without reducing load weight or shift rate).

> [!example] Worked Example 4. Multi-Task Composite Lifting Index ($CLI$)
> During a 45-minute batch loading cycle (short duration $\le 1\text{ h}$, all lifts at $V \ge 75\text{ cm}$), a machine tender performs three distinct lifting subtasks:
> - **Task 1:** $L_1 = 14.0\text{ kg}$, $FIRWL_1 = 15.0\text{ kg}$, $F_1 = 1\text{ lift/min}$.
> - **Task 2:** $L_2 = 10.0\text{ kg}$, $FIRWL_2 = 13.5\text{ kg}$, $F_2 = 2\text{ lifts/min}$.
> - **Task 3:** $L_3 = 8.0\text{ kg}$, $FIRWL_3 = 16.0\text{ kg}$, $F_3 = 1\text{ lift/min}$.
>
> Compute the Composite Lifting Index ($CLI$) and assess whether the combined job stays within the NIOSH threshold.
>
> **Basis:** Multi-task NIOSH procedure (*NIOSH 1994 pp. 42 to 48*); short-duration ($V \ge 75\text{ cm}$) frequency multipliers: $FM(1) = 0.94$, $FM(2) = 0.91$, $FM(3) = 0.88$, $FM(4) = 0.84$.
>
> **Step 1. Compute $STRWL$, $STLI$, and $FILI$ for each subtask.**
> - Task 1: $STRWL_1 = 15.0(0.94) = 14.10\text{ kg}$; $STLI_1 = 14.0 / 14.10 = 0.993$; $FILI_1 = 14.0 / 15.0 = 0.933$.
> - Task 2: $STRWL_2 = 13.5(0.91) = 12.29\text{ kg}$; $STLI_2 = 10.0 / 12.29 = 0.814$; $FILI_2 = 10.0 / 13.5 = 0.741$.
> - Task 3: $STRWL_3 = 16.0(0.94) = 15.04\text{ kg}$; $STLI_3 = 8.0 / 15.04 = 0.532$; $FILI_3 = 8.0 / 16.0 = 0.500$.
>
> **Step 2. Rank by descending $STLI$ and sum cumulative frequencies.**
> Order is already Task 1 ($0.993$) $>$ Task 2 ($0.814$) $>$ Task 3 ($0.532$).
> - $F_1 = 1\text{ /min} \implies FM_1 = 0.94$
> - $F_1 + F_2 = 3\text{ /min} \implies FM_{1,2} = 0.88$
> - $F_1 + F_2 + F_3 = 4\text{ /min} \implies FM_{1,2,3} = 0.84$
>
> **Step 3. Compute $CLI$.**
> $$CLI = STLI_1 + FILI_2 \left(\frac{1}{FM_{1,2}} - \frac{1}{FM_1}\right) + FILI_3 \left(\frac{1}{FM_{1,2,3}} - \frac{1}{FM_{1,2}}\right)$$
> $$CLI = 0.993 + 0.741\left(\frac{1}{0.88} - \frac{1}{0.94}\right) + 0.500\left(\frac{1}{0.84} - \frac{1}{0.88}\right)$$
> $$CLI = 0.993 + 0.741(0.07253) + 0.500(0.05411) = 0.993 + 0.054 + 0.027 = 1.074$$
>
> > [!success] Answer
> > $CLI = 1.07$. Even though every individual subtask has $STLI < 1.0$, their combined lifting frequency pushes the composite job slightly above $1.0$. Task 1 needs a modest geometry or pacing adjustment.

---

## 4. Postural assessment, anthropometry, and workstation design

### 4.1 Postural screening tools: RULA vs. REBA

When a job involves seated assembly, welding, inspection, or awkward non-lifting postures where the NIOSH Lifting Equation does not apply, ergonomists use structured observational scoring worksheets. The two standard tools in plant audits are **RULA** (Rapid Upper Limb Assessment) and **REBA** (Rapid Entire Body Assessment) *(McAtamney & Corlett 1993 pp. 91 to 99; Hignett & McAtamney 2000 pp. 201 to 205)*.

| Feature | RULA (McAtamney & Corlett, 1993) | REBA (Hignett & McAtamney, 2000) |
|---|---|---|
| **Primary application** | Sedentary or standing upper-limb tasks (bench assembly, VDT, sewing, lab work) | Dynamic, whole-body, or unstable tasks (warehousing, maintenance, construction, patient handling) |
| **Body regions scored** | Group A: upper arm, lower arm, wrist, wrist twist; Group B: neck, trunk, simple leg support | Group A: trunk, neck, legs (knee flexion and weight bearing); Group B: upper arm, lower arm, wrist |
| **Modifiers added** | Muscle use (static $> 1\text{ min}$ or $\ge 4\text{ /min}$) and force/load | Load/force, coupling (grip quality), and activity score (static, repetitive, rapid posture change) |
| **Final score range** | **1 to 7** (4 Action Levels) | **1 to 15** (5 Risk Levels) |
| **Action thresholds** | 1 to 2: Acceptable; 3 to 4: Investigate/change may be needed; 5 to 6: Change soon; 7: Change immediately | 1: Negligible; 2 to 3: Low; 4 to 7: Medium; 8 to 10: High; 11 to 15: Very high (implement change now) |

> [!tip] Quick fact
> **Rule of thumb for tool selection:** use **RNLE** for two-handed repetitive lifting, **RULA** when hands, wrists, shoulders, and neck drive the strain (seated/bench work), and **REBA** when trunk bending, kneeling, unstable footing, or grip coupling dominate the task.

### 4.2 Engineering anthropometry and normal-distribution percentile rules

Human body dimensions (stature, seated eye height, elbow height, grip reach, shoulder breadth) follow an approximately normal distribution described by a population mean $\mu$ and standard deviation $\sigma$ (see [[Probability & statistics]]). Any design percentile $X_p$ is computed from the standard normal deviate $z_p$:

$$X_p = \mu + z_p \sigma$$

with $z_{5} = -1.645$, $z_{95} = +1.645$, $z_{1} = -2.326$, and $z_{99} = +2.326$ *(Bridger pp. 62 to 76; Sanders & McCormick pp. 415 to 428)*.

Designing for the **50th percentile ("average person") is a classic engineering failure**: a doorway sized to average height hits half the workforce in the forehead, and a reach distance sized to average arm length leaves half the workforce unable to reach the emergency stop. Instead, three cardinal rules govern anthropometric sizing:

1. **Design for the upper extreme (95th or 99th percentile male) for clearances:** doorways, maintenance hatches, kneehole depth, helmet/guard openings, and overhead catwalk clearances must fit the largest user plus clothing/PPE allowances (shoes, hard hats, insulated gloves).
2. **Design for the lower extreme (5th or 1st percentile female) for reaches and activation forces:** emergency-stop buttons, valve handwheels, control levers, and maximum grip spans must be reachable and operable by the smallest, weakest user.
3. **Design for an adjustable range (5th percentile female to 95th percentile male) for fit and posture:** chair heights, monitor stands, and assembly benches should adjust across the central $90\%$ span of the mixed workforce.

![[bosh-ergo-04-anthropometry-workstation.webp|480]]
*Left: anthropometric normal-distribution sizing rules (5th percentile for reach, 95th percentile for clearance, 5th to 95th for adjustability). Right: standing workstation height offsets relative to standing elbow height (Grandjean; ISO 14738).*

### 4.3 Standing/seated workstation geometry and hand-tool ergonomics

The single most important vertical reference in workstation design is the worker's **elbow height** (with shoulders relaxed and upper arms hanging vertically). Positioning the work surface relative to elbow height prevents hunched shoulders (surface too low) and shrugged, fatigued trapezius muscles (surface too high) *(Bridger pp. 82 to 94; ISO 14738:2002)*:

- **Precision work** (electronic soldering, fine gauging, drafting): **$5\text{ to }10\text{ cm}$ above elbow height** (brings visual detail closer to the eyes and allows forearm support).
- **Light assembly and bench work** (packing, light mechanical fitting): **$5\text{ to }10\text{ cm}$ below elbow height** (keeps forearms horizontal and wrists neutral).
- **Heavy manual work** (filing, sawing, heavy wrenching, lifting): **$15\text{ to }30\text{ cm}$ below elbow height** (lets the worker apply downward upper-body weight and mechanical advantage).

For **seated VDT and control-room workstations**, position the top of the monitor at or slightly below eye level ($15^\circ\text{ to }20^\circ$ downward gaze), keep elbows near $90^\circ$ with wrists neutral, support the lumbar curve, and keep knees near $90^\circ$ with feet flat on the floor or a footrest. Follow the **20-20-20 rule** for visual fatigue (every $20\text{ min}$, look at an object $20\text{ ft}$ away for $20\text{ s}$).

For **hand-tool ergonomics**, apply the principle **"bend the tool, not the wrist"**: angled pistol-grip or bent-handle tools keep the wrist straight (avoiding ulnar deviation, which compresses the carpal tunnel and cuts grip strength by up to $25\%$). Optimal cylindrical power-grip handle diameter is **$30\text{ to }50\text{ mm}$** ($1.2\text{ to }2.0\text{ in.}$), handle length should exceed palm breadth ($\ge 100\text{ to }125\text{ mm}$) so the handle end does not dig into the palm, and two-handled pliers should have a spring return and non-conductive, slightly compressible grip sleeves *(Bridger pp. 139 to 145)*.

> [!example] Worked Example 5. Anthropometric Sizing of a Plant Maintenance Station
> A Philippine manufacturing plant designs a new standing inspection station and overhead maintenance hatch for a mixed adult workforce with the following representative anthropometric parameters:
> - Adult male stature: $\mu = 1{,}650\text{ mm}$, $\sigma = 65\text{ mm}$.
> - Adult female functional forward grip reach: $\mu = 660\text{ mm}$, $\sigma = 38\text{ mm}$.
> - Adult female standing elbow height: $\mu = 980\text{ mm}$, $\sigma = 45\text{ mm}$.
> - Adult male standing elbow height: $\mu = 1{,}045\text{ mm}$, $\sigma = 50\text{ mm}$.
>
> Determine: **(a)** minimum clear hatch height accommodating the 95th-percentile male wearing safety shoes ($+25\text{ mm}$) and a hard hat ($+75\text{ mm}$); **(b)** maximum horizontal distance for an emergency-stop button reachable by the 5th-percentile female without leaning; and **(c)** the vertical adjustment range for a light-assembly bench set $75\text{ mm}$ below elbow height from the 5th-percentile female to the 95th-percentile male.
>
> **Basis:** Normal percentile sizing $X_p = \mu + z_p\sigma$ with $z_{95} = +1.645$ and $z_{5} = -1.645$ (*Bridger Ch. 2*; *ISO 14738*).
>
> **Step 1. Minimum hatch clearance (95th-percentile male + PPE allowance).**
> $$X_{95,\text{stature}} = 1{,}650\text{ mm} + (1.645)(65\text{ mm}) = 1{,}650 + 106.9 = 1{,}756.9\text{ mm}$$
> $$H_{\text{hatch,min}} = 1{,}756.9\text{ mm} + 25\text{ mm} + 75\text{ mm} = 1{,}856.9\text{ mm} \approx 1{,}860\text{ mm}$$
>
> **Step 2. Maximum emergency-stop reach (5th-percentile female).**
> $$X_{5,\text{reach}} = 660\text{ mm} + (-1.645)(38\text{ mm}) = 660 - 62.5 = 597.5\text{ mm}$$
>
> **Step 3. Adjustable light-assembly bench range (5th-percentile female to 95th-percentile male).**
> $$E_{5,\text{F}} = 980\text{ mm} - (1.645)(45\text{ mm}) = 980 - 74.0 = 906.0\text{ mm}$$
> $$E_{95,\text{M}} = 1{,}045\text{ mm} + (1.645)(50\text{ mm}) = 1{,}045 + 82.3 = 1{,}127.3\text{ mm}$$
> Subtracting $75\text{ mm}$ for light assembly:
> $$H_{\text{bench,low}} = 906.0 - 75 = 831.0\text{ mm}, \qquad H_{\text{bench,high}} = 1{,}127.3 - 75 = 1{,}052.3\text{ mm}$$
>
> > [!success] Answer
> > **(a)** Minimum clear hatch height: **$1{,}857\text{ mm}$** (specify $1{,}860\text{ mm}$).
> > **(b)** Maximum E-stop reach distance: **$597.5\text{ mm}$** (specify $\le 595\text{ mm}$).
> > **(c)** Bench adjustment range: **$831\text{ mm}$ to $1{,}052\text{ mm}$** (a $221\text{ mm}$ travel stroke).

---

## 5. Occupational vibration, metabolic workload, and fatigue recovery

### 5.1 Hand-Arm Vibration (HAV) and Whole-Body Vibration (WBV)

Mechanical vibration enters the body through two distinct paths, each governed by its own ISO standard and physiological resonance band *(ISO 5349-1:2001; ISO 2631-1:1997; EU Directive 2002/44/EC; Bridger pp. 395 to 412)*:

- **Hand-Arm Vibration (HAV, ISO 5349-1):** enters through the fingers and palms from hand-held or hand-guided power tools (grinders, impact wrenches, jackhammers, chainsaws) across $8\text{ to }1{,}000\text{ Hz}$. Chronic exposure causes **Hand-Arm Vibration Syndrome (HAVS)**: vascular spasms causing finger blanching ("vibration white finger"), sensory nerve numbness, and loss of grip dexterity.
- **Whole-Body Vibration (WBV, ISO 2631-1):** enters through the seat or feet of forklift drivers, heavy-equipment operators, and standing press operators across $0.5\text{ to }80\text{ Hz}$. The human thoraco-abdominal and lumbar spine system resonates strongly at **$4\text{ to }8\text{ Hz}$ vertically** (and $1\text{ to }2\text{ Hz}$ horizontally), amplifying seat acceleration directly into the lumbar discs and accelerating low-back degeneration.

### 5.2 Daily vibration exposure $A(8)$ and exposure limits

Triaxial accelerometers measure frequency-weighted root-mean-square (rms) accelerations along three orthogonal axes ($x, y, z$). For **HAV**, all three axes carry equal weight in the vibration total value $a_{hv}$:

$$a_{hv} = \sqrt{a_{hwx}^2 + a_{hwy}^2 + a_{hwz}^2}$$

For **WBV**, horizontal axes ($x, y$) receive a $1.4$ weighting factor relative to the vertical $z$-axis ($1.4 a_{wx}$, $1.4 a_{wy}$, $1.0 a_{wz}$), and exposure is assessed using the **highest weighted single axis** (rather than the vector sum under Directive 2002/44/EC).

To compare any operating duration $T$ against an 8-hour reference shift ($T_0 = 8\text{ h}$), compute the **daily vibration exposure $A(8)$** using the energy-equivalent square-root time rule:

$$A(8) = a_v \sqrt{\frac{T}{T_0}}$$

When a worker uses $n$ different vibrating tools during one shift, partial exposures combine in root-sum-of-squares (not linearly):

$$A(8) = \sqrt{\sum_{i=1}^{n} \left[A_i(8)\right]^2} = \sqrt{\frac{1}{T_0} \sum_{i=1}^{n} a_{v,i}^2 T_i}$$

Solving for maximum allowable operating time $T_{\max}$ at a target $A(8)$ limit gives:

$$T_{\max} = T_0 \left(\frac{A(8)_{\text{limit}}}{a_v}\right)^2$$

| Vibration Type & Standard | Exposure Action Value (EAV) | Exposure Limit Value (ELV) | Mandatory Action Above EAV |
|---|---|---|---|
| **Hand-Arm Vibration (HAV)** (ISO 5349-1 / 2002/44/EC) | **$2.5\text{ m/s}^2$** | **$5.0\text{ m/s}^2$** | Technical/organizational controls, low-vibration tools, medical surveillance |
| **Whole-Body Vibration (WBV)** (ISO 2631-1 / 2002/44/EC) | **$0.5\text{ m/s}^2$** (or VDV $9.1\text{ m/s}^{1.75}$) | **$1.15\text{ m/s}^2$** (or VDV $21\text{ m/s}^{1.75}$) | Suspension seating, floor leveling, speed limits, health monitoring |

![[bosh-ergo-05-vibration-exposure-limits.webp|480]]
*Allowable daily operating duration $T$ vs. frequency-weighted hand-arm vibration magnitude $a_{hv}$ for the ISO 5349 / Directive 2002/44/EC Action Value ($2.5\text{ m/s}^2$) and Limit Value ($5.0\text{ m/s}^2$). Plotted from $T = 8(A(8)/a_{hv})^2$.*

> [!tip] Quick fact
> Because $T_{\max}$ scales with the **inverse square** of vibration magnitude ($1/a_v^2$), cutting a tool's vibration acceleration in half (e.g., from $6.0\text{ m/s}^2$ to $3.0\text{ m/s}^2$ with an anti-vibration handle) **quadruples** the safe daily operating time.

### 5.3 Metabolic workload and Murrell's rest allowance

Sustained whole-body physical work is limited by aerobic oxygen uptake ($\dot{V}\text{O}_{2\max}$). To avoid progressive cardiovascular fatigue across an 8-hour shift, industrial physiology caps average shift metabolic expenditure $M_{\text{std}}$ at roughly **$33\%$ of aerobic capacity**, corresponding to **$5.0\text{ kcal/min}$** ($\approx 350\text{ W}$) for average industrial male workers and **$3.5\text{ to }4.0\text{ kcal/min}$** ($\approx 245\text{ to }280\text{ W}$) for mixed or female workforces *(Bridger pp. 210 to 218; NIOSH 1994 p. 5)*.

When a task demands a higher working metabolic rate $M > M_{\text{std}}$ (such as shoveling, boiler maintenance, or heavy manual hauling), **Murrell's rest-allowance equation** determines the fraction $R$ of total shift time that must be allocated to seated or standing rest (at resting metabolic rate $M_{\text{rest}} \approx 1.5\text{ kcal/min}$) so the time-weighted average equals $M_{\text{std}}$:

$$R = \frac{M - M_{\text{std}}}{M - 1.5}$$

where $M$ and $M_{\text{std}}$ are in $\text{kcal/min}$, and $R \times 100\%$ gives the percentage of total shift time spent resting (so rest minutes per 60-minute hour equal $60 R$).

> [!example] Worked Example 6. Multi-Tool Hand-Arm Vibration $A(8)$ and Murrell Rest Allowance
> A plant maintenance technician uses two hand-held power tools during an 8-hour shift:
> - **Angle grinder:** $a_{hv,1} = 4.8\text{ m/s}^2$ for $T_1 = 1.5\text{ h}$.
> - **Pneumatic impact wrench:** $a_{hv,2} = 6.5\text{ m/s}^2$ for $T_2 = 0.75\text{ h}$.
>
> **(a)** Calculate each partial exposure and the combined daily exposure $A(8)$, and compare with Directive 2002/44/EC limits.
> **(b)** If the technician uses only the impact wrench, find the maximum daily operating time to reach the EAV ($2.5\text{ m/s}^2$) and the ELV ($5.0\text{ m/s}^2$).
> **(c)** During a separate heavy furnace-cleaning task requiring $M = 7.2\text{ kcal/min}$ against a $5.0\text{ kcal/min}$ shift standard, calculate the required rest minutes per hour using Murrell's formula.
>
> **Basis:** ISO 5349-1 / Directive 2002/44/EC ($T_0 = 8\text{ h}$); Murrell rest allowance ($M_{\text{rest}} = 1.5\text{ kcal/min}$).
>
> **Step 1. Partial and combined HAV $A(8)$.**
> $$A_1(8) = (4.8\text{ m/s}^2)\sqrt{\frac{1.5\text{ h}}{8\text{ h}}} = 2.078\text{ m/s}^2$$
> $$A_2(8) = (6.5\text{ m/s}^2)\sqrt{\frac{0.75\text{ h}}{8\text{ h}}} = 1.990\text{ m/s}^2$$
> $$A(8) = \sqrt{(2.078)^2 + (1.990)^2} = \sqrt{4.320 + 3.961} = 2.878\text{ m/s}^2$$
> Because $2.5 < 2.88 < 5.0\text{ m/s}^2$, the shift exceeds the **Exposure Action Value** (requiring controls and health surveillance) but stays below the **Exposure Limit Value**. Notice that neither tool alone exceeded $2.5\text{ m/s}^2$, yet together they do.
>
> **Step 2. Maximum operating times for the impact wrench alone ($a_{hv,2} = 6.5\text{ m/s}^2$).**
> $$T_{\text{EAV}} = (8\text{ h})\left(\frac{2.5}{6.5}\right)^2 = 1.183\text{ h} = 71.0\text{ min}$$
> $$T_{\text{ELV}} = (8\text{ h})\left(\frac{5.0}{6.5}\right)^2 = 4.734\text{ h} = 284.0\text{ min}$$
>
> **Step 3. Murrell rest allowance.**
> $$R = \frac{7.2 - 5.0}{7.2 - 1.5} = \frac{2.2}{5.7} = 0.3860 \quad (38.6\%)$$
> $$\text{Rest per hour} = 0.3860 \times 60\text{ min} = 23.2\text{ min/h}$$
>
> > [!success] Answer
> > **(a)** $A_1(8) = 2.08\text{ m/s}^2$, $A_2(8) = 1.99\text{ m/s}^2$, combined $A(8) = 2.88\text{ m/s}^2$ (exceeds EAV of $2.5\text{ m/s}^2$, below ELV of $5.0\text{ m/s}^2$).
> > **(b)** Impact wrench alone: $T_{\text{EAV}} = 71\text{ min}$ ($1.18\text{ h}$); $T_{\text{ELV}} = 284\text{ min}$ ($4.73\text{ h}$).
> > **(c)** Murrell rest allowance: **$38.6\%$** of shift time, or **$23.2\text{ min}$ of rest per hour**.

---

## 6. Human factors engineering, controls, displays, and human error

### 6.1 Information processing, working memory, and Signal Detection Theory

Industrial accidents frequently stem from cognitive overload rather than muscle failure: an operator misreads a pressure gauge, misses a faint alarm in a noisy turbine hall, or hits the wrong toggle switch under time pressure. Human information processing moves through four sequential stages: **sensory perception**, **working memory / decision making**, **response selection**, and **motor execution** *(Sanders & McCormick pp. 55 to 75; Bridger pp. 310 to 335)*.

- **Working memory capacity:** classically $7 \pm 2$ chunks (Miller, 1956), and closer to **$4$ chunks** under high-stress multitasking (Cowan). Grouping panel gauges by functional subsystem ("chunking") prevents working-memory overflow.
- **Vigilance decrement:** sustained monitoring of rare abnormal signals (boiler room SCADA screens, automated inspection lines) degrades sharply after **$20\text{ to }30\text{ minutes}$**.
- **Signal Detection Theory (SDT):** frames operator detection of a hazardous signal against background noise into four outcomes: **Hit** (signal present, detected), **Miss** (signal present, missed), **False Alarm** (noise only, alarm triggered), and **Correct Rejection** (noise only, ignored). Sensitivity **$d'$** depends on signal-to-noise ratio (improved by louder, distinct alarms or clearer contrast), whereas response criterion **$\beta$** reflects the operator's bias (too many false alarms cause "cry-wolf" alarm fatigue that shifts $\beta$ upward and increases misses).

### 6.2 Quantitative human-performance laws: Hick-Hyman Law and Fitts's Law

Two empirical logarithmic laws quantify how panel layout and control geometry govern human response speed *(Sanders & McCormick pp. 62 to 68, 302 to 310; Bridger pp. 345 to 358)*:

> [!info] Hick-Hyman Law (Choice Reaction Time)
> **Choice reaction time ($RT$)** increases linearly with the information entropy $H_T$ (in bits) of the stimulus alternatives:
>
> $$RT = a + b H_T$$
>
> For $n$ equiprobable alternatives, $H_T = \log_2(n)$ (or $\log_2(n + 1)$ when including the no-signal state):
>
> $$RT = a + b \log_2(n)$$
>
> For unequal probabilities $p_i$, Shannon entropy governs: $H_T = -\sum_{i=1}^{n} p_i \log_2(p_i)$.
>
> Units: $RT$ and intercept $a$ in $\text{ms}$ (or $\text{s}$); slope $b$ in $\text{ms/bit}$ (typically $100\text{ to }180\text{ ms/bit}$ for unpracticed tasks).

> [!info] Fitts's Law (Aimed Movement Time)
> **Movement time ($MT$)** to reach and actuate a target control of width $W$ located at distance $D$ from the starting hand position grows linearly with the dimensionless **Index of Difficulty ($ID$)** in bits:
>
> $$MT = a + b \cdot ID$$
>
> - **Shannon formulation (modern standard, always $\ge 0$):** $ID = \log_2\left(\frac{D}{W} + 1\right)$
> - **Original Fitts formulation (1954):** $ID = \log_2\left(\frac{2D}{W}\right)$
>
> Units: $D$ and $W$ in any matching length unit ($\text{mm}$ or $\text{cm}$); $ID$ in $\text{bits}$; $MT$ in $\text{ms}$.

![[bosh-ergo-06-fitts-hick-control-compatibility.webp|480]]
*Left: Hick-Hyman logarithmic growth of choice reaction time with the number of alternatives $n$. Right: Fitts's Law movement time vs. distance-to-width ratio $D/W$ (Shannon formulation), which shows how moving and enlarging an E-stop cuts movement time.*

### 6.3 Control-display compatibility, error taxonomy, and Poka-Yoke

Physical control panels must align with natural **population stereotypes** (learned cultural and spatial expectations) so operators react correctly under stress without stopping to decode labels *(Sanders & McCormick pp. 312 to 340; Bridger pp. 360 to 378)*:

- **Spatial compatibility:** place each control directly beside or below its matching display, mirroring the physical layout of the equipment (for example, arranging four burner knobs in the same geometry as the four burners rather than a linear row).
- **Movement compatibility (Warrick's principle):** when a rotary knob sits next to a linear scale, the pointer on the side nearest the knob should move in the **same direction** as the nearest edge of the knob.
- **Standard mechanical stereotypes:** clockwise rotation increases a parameter (speed, temperature, pressure); **exception for fluid valves**, where standard right-hand screw threads make **counterclockwise open (increase flow)** and **clockwise close (shut off)**.
- **Coding and emergency controls:** combine color, shape, and location coding (red mushroom-head emergency stops with yellow collars, distinct lever shapes for crane hoist vs. trolley) so operators can identify controls by touch even in smoke or low light.

To connect human factors directly to **Reason's Swiss Cheese Model** from [[OSH legislation, HIRAC & industrial hygiene]], **Rasmussen's SRK framework** classifies operator errors into three cognitive tiers:
1. **Skill-based errors (slips and lapses):** automatic routine actions that go off track (hitting an adjacent switch or forgetting a valve step due to distraction).
2. **Rule-based mistakes:** applying a wrong stored procedure ("if-then" rule) to a misdiagnosed plant state.
3. **Knowledge-based mistakes:** improvising incorrectly during an unfamiliar emergency when no rule exists.

**Poka-Yoke (mistake-proofing)** eliminates skill-based slips physically rather than relying on training or warning signs: asymmetric connectors that cannot plug in backward, keyed interlocks that block guard opening while a shaft spins, and limit switches that prevent a press from cycling unless both hands depress dual palm buttons.

> [!tip] Quick fact
> **Valve stereotype trap:** on electrical dials and control knobs, **clockwise = increase**; on standard threaded fluid valves, **clockwise = close (decrease flow)** and **counterclockwise = open**. Never place an unfamiliar non-standard valve rotation next to standard process valves without clear directional arrows and mechanical stops.

> [!example] Worked Example 7. Industrial Control Panel Redesign (Hick-Hyman and Fitts's Laws)
> A legacy boiler control desk has $16$ ungrouped equiprobable alarm pushbuttons and a small $20\text{ mm}$ diameter emergency-stop button located $480\text{ mm}$ from the operator's neutral hand rest. An ergonomic upgrade groups the alarms into $4$ clear subsystem priority zones ($n = 4$) and installs a $60\text{ mm}$ mushroom-head E-stop $240\text{ mm}$ from the neutral rest. Using $a_{\text{HH}} = 150\text{ ms}$, $b_{\text{HH}} = 150\text{ ms/bit}$ for Hick-Hyman and $a_F = 100\text{ ms}$, $b_F = 120\text{ ms/bit}$ for Fitts's Law (Shannon form), compute the total emergency response time ($RT + MT$) before and after the upgrade and the percentage reduction.
>
> **Basis:** Hick-Hyman Law ($RT = a + b\log_2 n$) and Fitts's Law Shannon form ($MT = a + b\log_2(D/W + 1)$) (*Sanders & McCormick Ch. 3, 10*).
>
> **Step 1. Choice reaction time before and after ($n_1 = 16 \to n_2 = 4$).**
> $$RT_1 = 150 + 150\log_2(16) = 150 + 150(4) = 750.0\text{ ms}$$
> $$RT_2 = 150 + 150\log_2(4) = 150 + 150(2) = 450.0\text{ ms}$$
>
> **Step 2. Aimed movement time before and after.**
> $$ID_1 = \log_2\left(\frac{480\text{ mm}}{20\text{ mm}} + 1\right) = \log_2(25) = 4.644\text{ bits}$$
> $$MT_1 = 100 + 120(4.644) = 657.3\text{ ms}$$
> $$ID_2 = \log_2\left(\frac{240\text{ mm}}{60\text{ mm}} + 1\right) = \log_2(5) = 2.322\text{ bits}$$
> $$MT_2 = 100 + 120(2.322) = 378.6\text{ ms}$$
>
> **Step 3. Total response time and percentage reduction.**
> $$T_{\text{old}} = 750.0 + 657.3 = 1{,}407.3\text{ ms} \quad (1.41\text{ s})$$
> $$T_{\text{new}} = 450.0 + 378.6 = 828.6\text{ ms} \quad (0.83\text{ s})$$
> $$\text{Reduction} = \frac{1{,}407.3 - 828.6}{1{,}407.3} \times 100\% = 41.1\%$$
>
> > [!success] Answer
> > Total emergency response time drops from **$1{,}407\text{ ms}$** to **$829\text{ ms}$**, a reduction of **$579\text{ ms}$** (**$41.1\%$** faster).

---

## 7. Self-checks

> [!question]- 1. Why does holding a $15\text{ kg}$ box with arms extended generate a much larger L5/S1 spinal compressive force than holding the same $15\text{ kg}$ box against the torso?
> > [!success]- Answer
> > The erector spinae muscle pulls at a fixed, very short moment arm ($d_m \approx 5\text{ cm}$) behind the L5/S1 fulcrum. Moving the load farther horizontally increases $d_L$, raising the external bending moment $W_L d_L$ linearly; dividing by $d_m = 0.05\text{ m}$ multiplies every added $\text{N}\cdot\text{m}$ of moment by $20\text{ N}$ of muscle tension and disc compression.

> [!question]- 2. Under the Revised NIOSH Lifting Equation, a worker lifts a $14\text{ kg}$ box at $H = 50\text{ cm}$ with all other multipliers equal to $1.00$. Is the task acceptable, and what is the Lifting Index?
> > [!success]- Answer
> > $HM = 25 / 50 = 0.50$, so $RWL = 23(0.50) = 11.5\text{ kg}$ and $LI = 14 / 11.5 = 1.22 > 1.0$. The task exceeds the NIOSH design threshold and warrants reducing horizontal reach $H$.

> [!question]- 3. When evaluating a lifting task that requires precise placement into a machine fixture, should you compute $RWL$ only at the origin, only at the destination, or both?
> > [!success]- Answer
> > Compute $RWL$ at **both origin and destination** because precise placement constitutes significant control. The smaller $RWL$ (larger $LI$) governs the risk rating of the task.

> [!question]- 4. An engineer sizes a maintenance walkway overhead clearance using the 50th-percentile male height plus $50\text{ mm}$ for a hard hat. What is wrong with this design?
> > [!success]- Answer
> > Sizing a clearance to the 50th percentile leaves half the male workforce striking their heads on the overhead structure. Clearances must be designed for the **95th (or 99th) percentile male** plus footwear and PPE allowances.

> [!question]- 5. A standing technician does precision micrometer inspection on small machined bushings. Should the bench sit above or below standing elbow height, and why?
> > [!success]- Answer
> > **$5\text{ to }10\text{ cm}$ above standing elbow height.** Raising the surface brings small visual details closer to the eyes without forcing neck flexion and lets the forearms rest on the bench to steady fine hand movements.

> [!question]- 6. A worker uses a grinding tool rated at $a_{hv} = 5.0\text{ m/s}^2$ for $2.0\text{ hours}$ per shift. Does this exceed the ISO 5349 / Directive 2002/44/EC Exposure Action Value ($2.5\text{ m/s}^2$) or Exposure Limit Value ($5.0\text{ m/s}^2$)?
> > [!success]- Answer
> > $A(8) = 5.0\sqrt{2.0 / 8.0} = 5.0(0.5) = 2.50\text{ m/s}^2$. It sits exactly at the Exposure Action Value ($2.5\text{ m/s}^2$), triggering technical controls and health surveillance, while remaining well below the $5.0\text{ m/s}^2$ limit value.

> [!question]- 7. Under DOLE Department Order No. 184-17, what break schedule is mandated for Philippine workers whose jobs require prolonged sitting?
> > [!success]- Answer
> > Regular **5-minute breaks every 2 hours** of sitting time, paired with workplace measures that interrupt sedentary work with standing or walking, ergonomically designed or sit-stand workstations, awareness training, and medical surveillance.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. L5/S1 Static Biomechanical Equilibrium
- **Spot it:** Givens include worker body mass ($m_{\text{body}}$), external load mass ($m_L$), horizontal moment arms ($d_{\text{ub}}, d_L$), erector spinae moment arm ($d_m \approx 5\text{ cm}$), and torso inclination angle ($\theta$).
- **3-Minute Steps:**
  1. Convert masses to weights: $W_{\text{ub}} = 0.50\,m_{\text{body}} g$ (unless another fraction is given) and $W_L = m_L g$.
  2. Compute muscle tension from moment equilibrium: $F_m = (W_{\text{ub}} d_{\text{ub}} + W_L d_L) / d_m$ (keep all distances in meters).
  3. Compute disc compression $F_c = F_m + (W_{\text{ub}} + W_L)\cos\theta$ and shear $F_s = (W_{\text{ub}} + W_L)\sin\theta$.
  4. Compare $F_c$ against $3{,}400\text{ N}$ (NIOSH AL) and $6{,}400\text{ N}$ (NIOSH MPL), and $F_s$ against $500\text{ N}$.
- **Traps & conventions:** Mixing $\text{cm}$ and $\text{m}$ when dividing by $d_m$; forgetting to include $W_{\text{ub}}$ in the moment sum; using $\sin\theta$ for compression instead of $\cos\theta$ when $\theta$ is measured from the vertical.
- **Sanity check:** For a bent lift of $10\text{ to }20\text{ kg}$, $F_c$ is normally $2{,}000\text{ to }4{,}500\text{ N}$ (roughly $15\times\text{ to }25\times$ the load weight $W_L$).

### Pattern 2. Revised NIOSH Lifting Equation ($RWL$ and $LI$)
- **Spot it:** Givens specify load weight $L$, $H$, $V$, $D$, $A$, lifting frequency $F$, shift duration, and grip coupling.
- **3-Minute Steps:**
  1. Check unit system: metric uses $LC = 23\text{ kg}$ with $H, V, D$ in $\text{cm}$; US uses $LC = 51\text{ lb}$ with $H, V, D$ in $\text{in.}$
  2. Enforce bounds first: if $H \le 25\text{ cm}$, set $HM = 1.0$; if $D \le 25\text{ cm}$, set $DM = 1.0$; if $H > 63\text{ cm}$, $V > 175\text{ cm}$, $D > 175\text{ cm}$, or $A > 135^\circ$, that multiplier is $0$ ($RWL = 0$).
  3. Multiply $RWL = LC \cdot HM \cdot VM \cdot DM \cdot AM \cdot FM \cdot CM$, then compute $LI = L / RWL$.
  4. If significant control is stated at the destination, repeat for destination and report the smaller $RWL$ (higher $LI$).
- **Traps & conventions:** Plugging $H = 20\text{ cm}$ into $25/H$ and getting $HM = 1.25$ (illegal: every multiplier is capped at $1.00$); using $V$ in meters instead of centimeters inside $1 - 0.003|V - 75|$.
- **Sanity check:** $RWL$ cannot exceed $23\text{ kg}$ ($51\text{ lb}$); if $H = 50\text{ cm}$, $RWL$ must already be $\le 11.5\text{ kg}$.

### Pattern 3. Anthropometric Sizing and Workstation Geometry
- **Spot it:** Givens list population mean $\mu$ and standard deviation $\sigma$ for stature, reach, or elbow height, asking for minimum clearance, maximum reach, or adjustable range.
- **3-Minute Steps:**
  1. Match the design rule: Clearance $\to$ 95th male ($+1.645\sigma$); Reach $\to$ 5th female ($-1.645\sigma$); Adjustability $\to$ 5th female to 95th male.
  2. Compute $X_p = \mu + z_p\sigma$.
  3. Add PPE/shoe allowances to clearances (and subtract bench offsets from elbow height: $+5\text{ to }+10\text{ cm}$ precision, $-5\text{ to }-10\text{ cm}$ light, $-15\text{ to }-30\text{ cm}$ heavy).
- **Traps & conventions:** Using $+1.645$ for reach (leaves short workers unable to reach) or $-1.645$ for clearance; forgetting shoe ($+25\text{ mm}$) and hard-hat ($+75\text{ mm}$) allowances.
- **Sanity check:** 95th-percentile clearance must exceed $\mu$; 5th-percentile reach must be smaller than $\mu$.

### Pattern 4. Vibration $A(8)$, Murrell Rest, and Fitts / Hick-Hyman
- **Spot it:** Triaxial or tool vibration magnitudes $a_{hv}$ with durations $T_i$, metabolic rate $M$ ($\text{kcal/min}$), or control-panel target width $W$, distance $D$, and choice count $n$.
- **3-Minute Steps:**
  1. For vibration: compute $A_i(8) = a_{v,i}\sqrt{T_i / 8}$, combine via $A(8) = \sqrt{\sum A_i(8)^2}$, and check against $2.5 / 5.0\text{ m/s}^2$ (HAV) or $0.5 / 1.15\text{ m/s}^2$ (WBV).
  2. For Murrell rest: compute $R = (M - M_{\text{std}}) / (M - 1.5)$ and multiply by $60\text{ min/h}$.
  3. For panel speed: compute $RT = a + b\log_2(n)$ and $MT = a + b\log_2(D/W + 1)$, using $\log_2(x) = \ln(x)/\ln(2)$ on a scientific calculator.
- **Traps & conventions:** Adding $A_1(8) + A_2(8)$ linearly instead of root-sum-of-squares; using base-10 $\log_{10}$ instead of base-2 $\log_2$ in Fitts's or Hick-Hyman Law.
- **Sanity check:** Combined $A(8)$ is always larger than the largest partial $A_i(8)$ but smaller than their arithmetic sum; $R$ must lie between $0$ and $1$.

---

## Appendix A. Formula sheet

| Category | Equation | Symbols and Units |
|---|---|---|
| **L5/S1 Erector Spinae Force** | $F_m = \dfrac{W_{\text{ub}} d_{\text{ub}} + W_L d_L}{d_m}$ | $W_{\text{ub}} \approx 0.50 W_{\text{body}}$ ($\text{N}$), $W_L$ ($\text{N}$), $d_m \approx 0.05\text{ m}$ |
| **L5/S1 Compression & Shear** | $F_c = F_m + (W_{\text{ub}} + W_L)\cos\theta$, $\quad F_s = (W_{\text{ub}} + W_L)\sin\theta$ | $\theta$ = trunk angle from vertical; NIOSH AL = $3{,}400\text{ N}$, MPL = $6{,}400\text{ N}$; shear AL = $500\text{ N}$ |
| **Revised NIOSH RWL** | $RWL = LC \times HM \times VM \times DM \times AM \times FM \times CM$ | $LC = 23\text{ kg}$ ($51\text{ lb}$); all multipliers $\in [0, 1]$ |
| **NIOSH Geometric Multipliers (Metric)** | $HM = \dfrac{25}{H}$, $VM = 1 - 0.003|V - 75|$, $DM = 0.82 + \dfrac{4.5}{D}$, $AM = 1 - 0.0032 A$ | $H, V, D$ in $\text{cm}$; $A$ in degrees |
| **Lifting Index & Composite LI** | $LI = \dfrac{L}{RWL}$, $\quad CLI = STLI_1 + \sum_{i=2}^k FILI_i\left(\dfrac{1}{FM_{1..i}} - \dfrac{1}{FM_{1..i-1}}\right)$ | Safe: $LI \le 1.0$; Redesign: $1.0 < LI \le 3.0$; High risk: $LI > 3.0$ |
| **Anthropometric Percentile** | $X_p = \mu + z_p \sigma$ | $z_5 = -1.645$, $z_{95} = +1.645$, $z_1 = -2.326$, $z_{99} = +2.326$ |
| **HAV Vector Sum** | $a_{hv} = \sqrt{a_{hwx}^2 + a_{hwy}^2 + a_{hwz}^2}$ | $a_{hv}$ in $\text{m/s}^2$ (frequency-weighted rms) |
| **Daily Vibration Exposure** | $A(8) = a_v \sqrt{\dfrac{T}{T_0}}$, $\quad A(8)_{\text{tot}} = \sqrt{\sum A_i(8)^2}$, $\quad T_{\max} = 8\left(\dfrac{A(8)_{\text{lim}}}{a_v}\right)^2$ | $T_0 = 8\text{ h}$; HAV EAV/ELV = $2.5 / 5.0\text{ m/s}^2$; WBV EAV/ELV = $0.5 / 1.15\text{ m/s}^2$ |
| **Murrell Rest Allowance** | $R = \dfrac{M - M_{\text{std}}}{M - 1.5}$ | $M, M_{\text{std}}$ in $\text{kcal/min}$ ($M_{\text{std}} = 5.0\text{ kcal/min}$ typical) |
| **Hick-Hyman Law** | $RT = a + b\log_2(n)$ (equiprobable), $\quad H_T = -\sum p_i \log_2 p_i$ | $RT, a$ in $\text{ms}$; $b$ in $\text{ms/bit}$; $H_T$ in $\text{bits}$ |
| **Fitts's Law** | $MT = a + b\log_2\left(\dfrac{D}{W} + 1\right)$ (Shannon) or $a + b\log_2\left(\dfrac{2D}{W}\right)$ | $D, W$ in matching length units; $MT$ in $\text{ms}$ |

---

## Appendix B. Board traps

1. **Allowing a NIOSH multiplier above $1.00$:** If $H = 20\text{ cm}$, $25/20 = 1.25$, which is invalid. Every NIOSH multiplier is capped at $1.00$ ($H \le 25\text{ cm} \implies HM = 1.00$; $D \le 25\text{ cm} \implies DM = 1.00$).
2. **Ignoring NIOSH zero-cutoffs:** If $H > 63\text{ cm}$, $V > 175\text{ cm}$, $D > 175\text{ cm}$, or $A > 135^\circ$, the multiplier drops abruptly to $0$ and forces $RWL = 0$ (manual lifting is not recommended).
3. **Mixing metric and US NIOSH constants:** Metric uses $LC = 23\text{ kg}$ with $25/H$, $0.003|V - 75|$, and $4.5/D$ (in $\text{cm}$); US Customary uses $LC = 51\text{ lb}$ with $10/H$, $0.0075|V - 30|$, and $1.8/D$ (in inches). Never plug meters into the centimeter equations.
4. **Confusing the $25\text{ kg}$ BOSH guideline with NIOSH $23\text{ kg}$:** Philippine BOSH SO2 handouts often quote $25\text{ kg}$ (ISO 11228-1 reference mass), whereas the Revised NIOSH Lifting Equation strictly uses $LC = 23\text{ kg}$ ($51\text{ lb}$). State which standard governs the calculation.
5. **Omitting upper-body weight $W_{\text{ub}}$ in L5/S1 equilibrium:** Even lifting zero external load while stooped forward generates over $1{,}400\text{ N}$ of spinal compression from torso weight alone. Always include $W_{\text{ub}} d_{\text{ub}}$.
6. **Swapping $\cos\theta$ and $\sin\theta$ in spinal compression/shear:** When $\theta$ is measured from the **vertical** ($\theta = 0^\circ$ upright), weight compresses the disc by $\cos\theta$ and shears it by $\sin\theta$. If a problem measures torso angle from the horizontal, swap the two functions.
7. **Designing clearances or reaches for the 50th percentile:** Designing for the average excludes $50\%$ of users. Use 95th percentile for clearances, 5th percentile for reach, and 5th-to-95th for adjustable ranges.
8. **Adding multi-tool vibration exposures linearly:** Partial daily vibration exposures $A_i(8)$ combine in **root-sum-of-squares** ($\sqrt{A_1^2 + A_2^2}$), not $A_1 + A_2$, because vibration energy scales with acceleration squared.
9. **Using the HAV vector sum for WBV Directive 2002/44/EC compliance:** HAV uses the triaxial vector sum $a_{hv}$, whereas WBV under Directive 2002/44/EC uses the **highest single weighted axis** ($1.4 a_{wx}$, $1.4 a_{wy}$, or $1.0 a_{wz}$).
10. **Using $\log_{10}$ instead of $\log_2$ in Fitts's and Hick-Hyman Laws:** Information entropy and Index of Difficulty are measured in **bits** (base 2). Using $\log_{10}$ underestimates time changes by a factor of $\ln(10)/\ln(2) \approx 3.32$.
11. **Applying electrical clockwise-to-increase stereotypes to fluid valves:** Standard threaded valves close clockwise and open counterclockwise, which is the opposite of the electrical dial stereotype.
12. **Forgetting DOLE DO 184-17 break frequency:** The mandated break for prolonged sitting in the Philippines is **5 minutes every 2 hours** (distinct from the 20-20-20 visual rule for screen fatigue).

---

## Appendix C. Source index

### Source mapping

| Reference Source | Chapters / Sections / Pages | Pack Sections |
|---|---|---|
| Chaffin, Andersson & Martin, *Occupational Biomechanics* (4th ed., 2006) | Ch. 6 to 8, pp. 140 to 265 (load-tolerance, anatomical levers, 2D L5/S1 static model) | Sections 1.2, 2.1, 2.2, Worked Examples 1 to 2 |
| Waters, Putz-Anderson & Garg, *Applications Manual for the Revised NIOSH Lifting Equation* (NIOSH Pub. 94-110, 1994) | pp. 1 to 65 (criteria, LC, 6 multipliers, FM/CM tables, LI, multi-task CLI) | Sections 2.2, 3.1, 3.2, Worked Examples 3 to 4 |
| Bridger, *Introduction to Human Factors and Ergonomics* (4th ed., 2018) | Ch. 2 to 4 (pp. 35 to 145: anthropometry, workstations, MMH, tools), Ch. 10 to 12 (pp. 210 to 218, 310 to 412: metabolism, cognition, vibration) | Sections 1.1, 3.3, 4.2, 4.3, 5.1, 5.3, 6.1 to 6.3, Worked Example 5 |
| Sanders & McCormick, *Human Factors in Engineering and Design* (7th ed., 1993) | Ch. 3 (pp. 55 to 90: information theory, SDT), Ch. 10 to 13 (pp. 295 to 430: Fitts, Hick-Hyman, compatibility, anthropometry) | Sections 1.1, 4.2, 6.1 to 6.3, Worked Example 7 |
| McAtamney & Corlett (1993) / Hignett & McAtamney (2000) | *Applied Ergonomics* 24(2), pp. 91 to 99 (RULA); 31(2), pp. 201 to 205 (REBA) | Section 4.1 |
| ISO 5349-1:2001, ISO 2631-1:1997, EU Directive 2002/44/EC, ISO 11228-1:2021, ISO 14738:2002 | Vibration weighting, EAV/ELV limits, manual lifting reference mass, workstation heights | Sections 3.2, 4.3, 5.1, 5.2, Worked Example 6 |
| Republic Act No. 11058, DOLE DO 184-17, DOLE DO 178-17, DOLE DO 237-22, PD 626 | Philippine OSH general duty, prolonged sitting/standing rules, telecommuting OSH, ECC | Section 1.3 |

### Figure inventory

| Figure Filename | Section | Basis / Description |
|---|---|---|
| `bosh-ergo-01-wmsd-load-tolerance-cycle.webp` | Section 1.2 | Load-tolerance margin curve under repetitive loading showing cumulative fatigue onset (adapted from *Chaffin et al.* pp. 144 to 146). |
| `bosh-ergo-02-l5s1-biomechanical-fbd.webp` | Section 2.2 | 2D sagittal-plane free-body diagram of upper torso at the L5/S1 intervertebral disc showing $W_{\text{ub}}$, $W_L$, $F_m$, $d_m$, $\theta$, $F_c$, and $F_s$ (*Chaffin et al.* pp. 168 to 172). |
| `bosh-ergo-03-niosh-geometry-multipliers.webp` | Section 3.2 | Two-panel sensitivity plot of $HM(H)$, $VM(V)$, and $AM(A)$ from the Revised NIOSH Lifting Equation (*NIOSH 1994* pp. 12 to 21). |
| `bosh-ergo-04-anthropometry-workstation.webp` | Section 4.2 | Two-panel diagram: normal-distribution 5th/95th percentile sizing rules and standing workstation height offsets relative to elbow height (*Bridger* Ch. 2; *ISO 14738*). |
| `bosh-ergo-05-vibration-exposure-limits.webp` | Section 5.2 | Allowable daily tool duration $T$ vs. $a_{hv}$ showing ISO 5349 / Directive 2002/44/EC Action ($2.5\text{ m/s}^2$) and Limit ($5.0\text{ m/s}^2$) curves with sample industrial tools. |
| `bosh-ergo-06-fitts-hick-control-compatibility.webp` | Section 6.2 | Two-panel plot of Hick-Hyman choice reaction time $RT(n)$ and Fitts's Law movement time $MT(D/W)$ showing the Worked Example 7 panel redesign gains. |
