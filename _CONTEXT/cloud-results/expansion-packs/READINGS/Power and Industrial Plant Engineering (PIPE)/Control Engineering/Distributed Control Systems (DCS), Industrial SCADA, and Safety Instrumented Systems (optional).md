---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Control Engineering
topic: "Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional)"
subtopic:
  - "Plant automation architecture, DCS, and industrial SCADA"
  - "Safety Instrumented Systems (SIS), LOPA, and functional safety"
concepts:
  - ISA-95 / Purdue reference architecture (Levels 0 through 4 and Level 3.5 Industrial DMZ)
  - architectural comparison of PLC, DCS, SCADA, and SIS
  - deterministic controller scan budgets and I/O marshalling
  - DCS redundancy (1+1 hot-standby CPUs, dual control highways, redundant power)
  - steady-state system availability (MTBF, MTTR), series vs. parallel reliability, and single-point-of-failure bottlenecks
  - bumpless auto/manual and cascade transfer in continuous process loops
  - wide-area SCADA telemetry (MTU, RTU, store-and-forward, Report-by-Exception)
  - industrial protocols (Modbus RTU/TCP, DNP3, IEC 61850, OPC UA, PROFINET)
  - serial radio polling cycle time and bandwidth utilization
  - high-performance HMI design (ANSI/ISA-101) and situational awareness
  - alarm management lifecycle, rationalization, and ISA-18.2 performance metrics
  - OT cybersecurity (IEC 62443), zones and conduits, and unidirectional data diodes
  - Layers of Protection, Independent Protection Layers (IPL), and Layer of Protection Analysis (LOPA)
  - Safety Instrumented Systems (SIS), Safety Instrumented Functions (SIF), and SIL 1-4 (IEC 61511 / IEC 61508)
  - failure mode taxonomy (safe vs. dangerous, detected vs. undetected), Diagnostic Coverage (DC), and Safe Failure Fraction (SFF)
  - hardware voting architectures (1oo1, 1oo2, 2oo2, 2oo3), Hardware Fault Tolerance (HFT), and Spurious Trip Rate (STR)
  - common-cause failure (beta factor), simplified PFDavg verification, and imperfect proof-test coverage (PTC)
  - de-energize-to-trip (DTT) vs. energize-to-trip (ETT) and partial stroke testing (PST)
  - NFPA 85 Boiler Burner Management Systems (BMS), pre-purge, and double block-and-bleed fuel trains
  - Process Safety Time (PSTime) vs. SIS response time verification
sources:
  - "Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp & Francis J. Doyle III, Process Dynamics and Control (4th ed., Wiley), Ch. 10, 21-22"
  - "Bela G. Liptak (ed.), Instrument Engineers' Handbook: Process Control and Optimization (4th ed., CRC Press), Vol. 2, Ch. 4-5, 8"
  - "Stuart A. Boyer, SCADA: Supervisory Control and Data Acquisition (4th ed., ISA)"
  - "Paul Gruhn & Harry L. Cheddie, Safety Instrumented Systems: Design, Analysis, and Justification (2nd ed., ISA), Ch. 3-6 (pp. 31-90)"
  - "ANSI/ISA-95 (Enterprise-Control System Integration) & IEC 62443 (Industrial Communication Networks - Network and System Security)"
  - "ANSI/ISA-18.2 / IEC 62682 (Management of Alarm Systems for the Process Industries) & ANSI/ISA-101 (Human Machine Interfaces)"
  - "IEC 61511 / ANSI/ISA-84.00.01 (Functional Safety - Safety Instrumented Systems for the Process Industry Sector) & IEC 61508"
  - "NFPA 85 (Boiler and Combustion Systems Hazards Code)"
status: unread
board-subject: PIPE
tags:
  - control-engineering
  - dcs
  - scada
  - safety-instrumented-systems
  - functional-safety
  - industrial-automation
  - pipe
  - optional
  - reading-pack
needs:
  - "[[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]]"
  - "[[Modeling, stability & PID controllers]]"
---

# Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional)

> [!abstract] Overview
> - **Section 1 (Plant automation hierarchy and controller architecture):** ISA-95 / Purdue levels (Levels 0 to 4 plus Level 3.5 DMZ), how PLC, DCS, SCADA, and SIS divide plant duties, and controller CPU scan budgeting (Worked Example 1).
> - **Section 2 (Distributed Control Systems hardware, redundancy, and availability):** Marshalling cabinets, hot-standby controller failover, bumpless PID transfer, dual control highways, and series vs. parallel availability math (Worked Example 2).
> - **Section 3 (Industrial SCADA, remote telemetry, and communication protocols):** RTUs, Master Terminal Units, Report-by-Exception with store-and-forward, protocol selection (Modbus, DNP3, IEC 61850, OPC UA), and serial radio polling latency (Worked Example 3).
> - **Section 4 (High-performance HMI, alarm management, and OT cybersecurity):** ANSI/ISA-101 display design, ANSI/ISA-18.2 alarm rationalization and flood metrics, and IEC 62443 zones, conduits, and data diodes (Worked Example 4).
> - **Section 5 (Layers of Protection and LOPA):** Concentric Independent Protection Layers (IPLs), why BPCS and SIS must remain physically independent, and Layer of Protection Analysis for SIL allocation (Worked Example 5).
> - **Section 6 (Safety Instrumented Systems, voting, and SIL verification):** IEC 61511 / IEC 61508 SIL 1 to 4 bands, failure-rate taxonomy ($\lambda_S, \lambda_{DD}, \lambda_{DU}$), Diagnostic Coverage, Safe Failure Fraction, MooN voting (1oo1, 1oo2, 2oo2, 2oo3), $\beta$-factor common-cause floor, and imperfect proof-test coverage (Worked Example 6).
> - **Section 7 (Plant safety applications: BMS, ESD, and Process Safety Time):** De-energize-to-trip vs. energize-to-trip, partial stroke testing, NFPA 85 boiler pre-purge and double block-and-bleed fuel trains, and Process Safety Time verification (Worked Example 7).
> - **Practice and reference tools:** Seven folded self-checks (Section 8), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index and figure specifications).

**Sources.** This optional expanded-learning pack synthesizes industrial control and functional safety engineering references: Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp, and Francis J. Doyle III, *Process Dynamics and Control* (4th ed., Wiley), cited as *(Seborg et al.)*; Bela G. Liptak (ed.), *Instrument Engineers' Handbook*, Vol. 2 (*Process Control and Optimization*, 4th ed., CRC Press), cited as *(Liptak Vol. 2)*; Stuart A. Boyer, *SCADA: Supervisory Control and Data Acquisition* (4th ed., ISA), cited as *(Boyer)*; Paul Gruhn and Harry L. Cheddie, *Safety Instrumented Systems: Design, Analysis, and Justification* (2nd ed., ISA), cited as *(Gruhn & Cheddie)*; and international standards ANSI/ISA-95, ANSI/ISA-18.2, ANSI/ISA-101, IEC 61511 / IEC 61508, IEC 62443, and NFPA 85.

**How to read this pack.** Sections 1 through 4 move upward from the field hardware in [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]] and the PID algorithms in [[Modeling, stability & PID controllers]] into plant-wide supervisory architecture (DCS, SCADA, HMI, alarm management, and OT security). Sections 5 through 7 shift focus to functional safety: how engineers quantify risk reduction with LOPA, verify SIL compliance using MooN voting and proof-test math, and design boiler Burner Management Systems and emergency shutdown interlocks.

**Assumed background.** ISA-5.1 P&ID tagging, 4 to 20 mA DC loops, HART/Fieldbus, sensor time constants ($\tau$) and dead time ($\theta$), and fail-safe control valves (FC/FO/FL) from [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]]; PID controller structure, anti-windup, and closed-loop stability from [[Modeling, stability & PID controllers]].

---

## 1. Plant automation hierarchy (ISA-95 / Purdue Model) and controller architecture

Walk into the central control building of a 300 MW combined-cycle power plant or a petrochemical refinery. On the process floor outside, thousands of pressure transmitters, thermocouples, and throttling globe valves handle individual physical variables as covered in [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]]. Inside the air-conditioned rack room, rows of marshalling cabinets terminate those 4 to 20 mA cable pairs onto I/O cards wired to redundant controllers, which feed operator consoles in the control room and send production totals across a firewall to the corporate enterprise network. Organizing thousands of loops so that a corporate billing update cannot trip a steam turbine requires a strict architectural boundary between physical control, supervisory operations, and business IT.

### 1.1 The ISA-95 / Purdue Reference Architecture

The **Purdue Enterprise Reference Architecture (PERA)**, standardized in **ANSI/ISA-95** and adopted for industrial cybersecurity in **IEC 62443**, divides a plant into six functional levels based on response-time requirements and physical risk *(ANSI/ISA-95; IEC 62443)*:

- **Level 0 (Physical Process):** Field sensors, transmitters, analytical probes, motors, and final control valves wired directly to pipes and vessels.
- **Level 1 (Basic Control / BPCS):** Deterministic controllers that execute PID loops, motor interlocks, and sequential logic continuously: Distributed Control System (DCS) controllers, Programmable Logic Controllers (PLCs), and Remote Terminal Units (RTUs).
- **Level 2 (Supervisory Control and HMI):** Control-room operator workstations, Human-Machine Interface (HMI) graphics, alarm servers, and SCADA Master Terminal Units (MTUs) where operators adjust setpoints, acknowledge alarms, and monitor trends.
- **Level 3 (Site Manufacturing Operations):** Plant-wide data historians, Manufacturing Execution Systems (MES), laboratory information systems, and maintenance asset management servers.
- **Level 3.5 (Industrial Demilitarized Zone, IDMZ):** A hardened security buffer containing dual firewalls, jump servers, patch proxies, and historian mirror brokers. Direct network traffic between Level 3 (Operational Technology, OT) and Level 4 (Information Technology, IT) is prohibited; all data transfers terminate and re-originate inside the IDMZ.
- **Level 4 and Level 5 (Enterprise IT and Corporate WAN):** Enterprise Resource Planning (ERP), fuel procurement, power dispatch billing, email, and corporate networks.

> [!tip] Quick fact
> The **IT/OT boundary** sits between **Level 3** (plant operations) and **Level 4** (enterprise IT), enforced by the **Level 3.5 Industrial DMZ**. A **Safety Instrumented System (SIS)** runs in an independent vertical lane from Level 0 sensors to a dedicated Safety PLC and dedicated shutdown valves, and sends only **read-only status** to the Level 2 HMI *(IEC 61511; IEC 62443; Gruhn & Cheddie Ch. 3, pp. 37-42)*.

![[ce-dcs-01-purdue-hierarchy-and-comparison.webp|580]]
*Figure 1.1: (a) ISA-95 / Purdue automation hierarchy showing Levels 0 through 5, the Level 3.5 Industrial DMZ, and the independent IEC 61511 Safety Instrumented System (SIS) lane; (b) operating regimes of PLC, SIS, DCS, and SCADA plotted by geographic span and typical control or update cycle time.*

### 1.2 Comparing PLC, DCS, SCADA, and SIS

Plant engineers frequently misuse "PLC," "DCS," and "SCADA" as interchangeable labels. Each platform evolved to solve a distinct physical control problem, and picking the wrong architecture creates either excessive cost or unacceptable reliability risk *(Liptak Vol. 2; Boyer; Seborg et al.)*.

| Dimension | PLC (Programmable Logic Controller) | DCS (Distributed Control System) | SCADA (Supervisory Control and Data Acquisition) | SIS (Safety Instrumented System) |
|---|---|---|---|---|
| **Primary job** | Fast discrete machine logic and skid control | Continuous regulatory plant control (hundreds to thousands of PID loops) | Wide-area supervisory monitoring and remote telemetry | Automatic hazard prevention and emergency shutdown (ESD / BMS) |
| **Typical scan / update time** | $1\text{ to }50\text{ ms}$ | $100\text{ ms to }1\text{ s}$ (deterministic) | $2\text{ to }60\text{ s}$ (communication-limited) | $10\text{ to }100\text{ ms}$ (certified safety scan) |
| **Geographic span** | Single machine or packaged skid ($< 100\text{ m}$) | Single plant or refinery site ($0.1\text{ to }3\text{ km}$) | Pipelines, water networks, power grids ($5\text{ to }1,000+\text{ km}$) | Dedicated hazard unit (boiler, reactor, compressor) |
| **Database architecture** | Separate controller tag list and HMI tag list | Single unified engineering database (controller, HMI, alarms, historian) | Central supervisory database polling remote RTUs / PLCs | Isolated, access-locked safety logic database |
| **Redundancy** | Optional (often simplex on skids) | Standard (1+1 hot-standby CPUs, dual networks, dual power) | Redundant central servers; WAN links tolerate dropouts | Certified fault-tolerant hardware (1oo2D, 2oo3 TMR) |
| **Communication tolerance** | Tight local bus | High-speed deterministic redundant Ethernet | Built for unreliable radio, cellular, or satellite links (store-and-forward) | Hardwired 4 to 20 mA / 24 V DC or certified safety bus |

> [!info] Determinism
> **Determinism** is the guarantee that a controller finishes reading inputs, solving control algorithms, and writing outputs within a fixed, bounded time interval $T_{\text{scan}}$ on every single cycle.
>
> Continuous PID loops tuned by the methods in [[Modeling, stability & PID controllers]] assume a constant sampling period $\Delta t$. If CPU overload stretches $\Delta t$ erratically, effective dead time $\theta$ increases and phase margin erodes, which drives a tuned loop toward oscillation *(Seborg et al. Ch. 17, pp. 300-325)*.
>
> *(Seborg et al. Ch. 17; Liptak Vol. 2)*

### 1.3 Deterministic controller CPU scan budgeting

A DCS controller executes tasks on fixed periodic schedules (for example, fast flow loops at $100\text{ ms}$, temperature loops at $500\text{ ms}$, and communication/diagnostics in background slices). Industrial engineering standards typically cap steady-state controller CPU utilization at **$50\%\text{ to }60\%$** so that abnormal plant upsets (alarm bursts, simultaneous historian reads, or hot-standby memory sync) never cause a task overrun *(Liptak Vol. 2)*.

> [!tip] Quick fact
> **DCS CPU loading rule of thumb:** Keep normal steady-state controller CPU utilization at or below **$60\%$** (and memory below $70\%$) to preserve deterministic execution margin during plant upsets and future loop expansion *(Liptak Vol. 2)*.

> [!example] Worked Example 1. DCS controller CPU scan budget and expansion headroom
> A DCS controller in a steam utility plant runs on a deterministic scan period of $T_{\text{scan}} = 100\text{ ms}$. It currently executes $45$ regulatory PID function blocks at $0.45\text{ ms}$ each, $120$ discrete motor/valve interlock blocks at $0.08\text{ ms}$ each, and $30$ analog input conditioning blocks at $0.12\text{ ms}$ each. System communications, hot-standby state synchronization, and diagnostics consume a fixed $18.0\text{ ms}$ per scan.
>
> (a) Compute the total execution time per scan and the controller CPU utilization percentage.
> (b) If the plant engineering standard caps steady-state CPU load at $60\%$, determine how many additional PID loops this controller can host without violating the standard.
>
> **Basis:** Additive task execution times within a single $100\text{ ms}$ periodic task; no preemption overhead beyond the stated $18.0\text{ ms}$ system allowance.
>
> **Step 1. Sum the execution times for all active blocks and overhead.**
> $$t_{\text{PID}} = 45 \times 0.45\text{ ms} = 20.25\text{ ms}$$
> $$t_{\text{disc}} = 120 \times 0.08\text{ ms} = 9.60\text{ ms}$$
> $$t_{\text{AI}} = 30 \times 0.12\text{ ms} = 3.60\text{ ms}$$
> $$t_{\text{total}} = 20.25\text{ ms} + 9.60\text{ ms} + 3.60\text{ ms} + 18.00\text{ ms} = 51.45\text{ ms}$$
>
> **Step 2. Compute steady-state CPU utilization.**
> $$\text{CPU Load} = \frac{t_{\text{total}}}{T_{\text{scan}}} \times 100\% = \frac{51.45\text{ ms}}{100.0\text{ ms}} \times 100\% = 51.45\%$$
>
> **Step 3. Compute available headroom to the $60\%$ cap and maximum additional PID loops.**
> $$t_{\text{cap}} = 0.60 \times 100.0\text{ ms} = 60.00\text{ ms}$$
> $$t_{\text{headroom}} = 60.00\text{ ms} - 51.45\text{ ms} = 8.55\text{ ms}$$
> $$N_{\text{extra}} = \left\lfloor \frac{8.55\text{ ms}}{0.45\text{ ms/loop}} \right\rfloor = \lfloor 19.0 \rfloor = 19\text{ loops (strictly } 18\text{ loops if leaving } >0\text{ ms margin; exactly } 19\text{ reaches } 60.00\%\text{)}$$
> *(Checking exact arithmetic: $18 \times 0.45 = 8.10\text{ ms}$ gives $59.55\%$; $19 \times 0.45 = 8.55\text{ ms}$ lands exactly on $60.00\%$).*
>
> > [!success] Answer
> > (a) Total execution time is **$51.45\text{ ms}$**, which equals **$51.45\%$ CPU load** (within the $60\%$ limit).
> > (b) Available headroom is **$8.55\text{ ms}$**. That budget fits up to **$19$ additional PID loops** (at exactly $60.00\%$, or **$18$ loops** to stay strictly below $60\%$).

---

## 2. Distributed Control Systems (DCS) hardware, redundancy, and loop execution

Open the steel doors of a DCS rack room in a baseload power station and you see two distinct rows of cabinets: **marshalling cabinets** and **system cabinets**. Field multicore cables from junction boxes on the boiler and turbine deck enter the marshalling cabinet, land on fused knife-disconnect terminal blocks (where technicians can isolate a single 4 to 20 mA loop without shutting down the rack), and cross-wire cleanly into prefabricated cables feeding the system cabinet. Inside the system cabinet sit dual 24 V DC power supplies fed from separate uninterruptible power supply (UPS) buses, redundant pairs of controller processors (CPU A and CPU B), redundant I/O buses, and dual industrial Ethernet switches connecting to the operator consoles.

### 2.1 Why "distributed" control replaced centralized mainframes

Early digital process control in the 1960s wired every plant sensor into a single central mainframe computer, so a mainframe crash froze every valve in the plant at once. A **Distributed Control System (DCS)** removes that single point of plant-wide failure by partitioning control geographically or functionally across independent controller pairs (for example, one redundant controller pair for Boiler Feedwater, another for Turbine Auxiliaries, and another for Cooling Water) connected by a high-speed redundant control highway *(Liptak Vol. 2; Seborg et al. Ch. 10, pp. 160-174)*.

Even if the entire supervisory Ethernet network fails and the operator screens go blank, each Level 1 DCS controller continues executing its local PID loops autonomously until communications are restored.

### 2.2 Hot-standby failover and bumpless transfer

In a **1+1 hot-standby** DCS controller pair, Controller A is the Primary (executing logic and driving outputs) while Controller B runs in lockstep over a dedicated high-speed fiber or backplane sync link, mirroring every PID integral accumulator, setpoint, timer, and alarm state on every scan. If Controller A suffers a hardware fault or power loss, Controller B assumes control within a single scan cycle (typically $< 50\text{ ms}$) with zero output bump.

The same continuity principle governs operator mode changes inside the DCS function blocks:

> [!info] Bumpless transfer
> **Bumpless transfer** is a controller initialization logic that prevents a sudden step jump ("bump") in the control valve output $u(t)$ when switching between **Manual** and **Automatic** modes (or between **Local** and **Cascade** setpoints).
>
> In **Manual mode**, the controller tracks the process variable ($SP \leftarrow PV$, called **setpoint tracking**) and forces the PID integral term to match the operator's manual valve command ($u_{\text{I}} \leftarrow u_{\text{manual}}$). At the instant the operator switches to **Auto**, error $e = SP - PV = 0$, so the valve remains smoothly at its current opening instead of slamming open or shut.
>
> *(Seborg et al. Ch. 8; Liptak Vol. 2)*

> [!tip] Quick fact
> **DCS unified database advantage:** When an engineer changes a transmitter range (say, $0\text{ to }10\text{ bar}$ to $0\text{ to }16\text{ bar}$) or adds an alarm limit in a DCS, the change propagates automatically from the engineering station to the controller, the HMI faceplate, the alarm server, and the historian. In a standalone PLC + HMI setup, engineers must maintain separate tag databases and keep them synchronized manually.

### 2.3 System availability, series vs. parallel redundancy, and single-point bottlenecks

Hardware reliability in continuous plants is quantified by **steady-state availability ($A$)**, the fraction of total calendar time that a repairable component or subsystem operates without forced outage *(Gruhn & Cheddie; Liptak Vol. 2)*:

$$A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}, \qquad U = 1 - A = \frac{\text{MTTR}}{\text{MTBF} + \text{MTTR}}$$

where $\text{MTBF}$ is the **Mean Time Between Failures** (hours), $\text{MTTR}$ is the **Mean Time To Repair** (hours, including fault detection, spare-part retrieval, replacement, and restart), and $U$ is **unavailability**. Expected annual downtime (in minutes per year, using $8,760\text{ h/yr} = 525,600\text{ min/yr}$) is:

$$\text{Downtime}_{\text{annual}} = U \times 8,760\text{ h/yr} = U \times 525,600\text{ min/yr}$$

When subsystems are combined in a reliability block diagram:
- **Series subsystems** (all $k$ blocks must work for the system to work):
  $$A_{\text{series}} = \prod_{i=1}^{k} A_i \approx 1 - \sum_{i=1}^{k} U_i \quad (\text{for } U_i \ll 1)$$
- **Parallel active-standby (1+1 redundant) subsystems** (system fails only if both independent units are down simultaneously):
  $$U_{\text{parallel}} = U_1 \cdot U_2 = U^2 \quad (\text{for identical units}), \qquad A_{\text{parallel}} = 1 - U^2$$

Notice the practical engineering consequence: making the CPU redundant squares its unavailability ($10^{-4}$ drops to $10^{-8}$), but placing a single **non-redundant** power supply, network switch, or I/O card in series immediately caps the entire system's availability at that weakest series link.

![[ce-dcs-02-dcs-redundancy-and-availability.webp|580]]
*Figure 2.1: (a) Dual-redundant DCS hardware architecture showing separate power supplies, active/hot-standby CPUs with high-speed state sync, dual Ethernet control highways, and I/O bus; (b) expected annual downtime versus controller MTTR demonstrating how a single non-redundant I/O card creates a reliability bottleneck.*

> [!example] Worked Example 2. DCS redundancy availability and single-point-of-failure analysis
> A boiler-control DCS CPU module has $\text{MTBF}_c = 40,000\text{ h}$ and $\text{MTTR}_c = 8.0\text{ h}$.
> (a) Compute the availability and expected annual downtime (in $\text{min/yr}$) of a single (simplex) CPU.
> (b) Compute the availability and expected annual downtime of a 1+1 hot-standby redundant CPU pair (assuming independent failures and flawless switchover).
> (c) The redundant CPU pair drives a critical feedwater valve through a single **non-redundant** analog output I/O card with $\text{MTBF}_{\text{IO}} = 120,000\text{ h}$ and $\text{MTTR}_{\text{IO}} = 4.0\text{ h}$. Compute the combined availability and expected annual downtime of the CPU-pair + I/O-card chain.
>
> **Basis:** Exponential failure/repair distributions, steady-state availability, $1\text{ yr} = 8,760\text{ h} = 525,600\text{ min}$.
>
> **Step 1. Single (simplex) CPU availability and downtime.**
> $$A_c = \frac{40,000\text{ h}}{40,000\text{ h} + 8.0\text{ h}} = 0.9998000$$
> $$U_c = 1 - A_c = \frac{8.0}{40,008} = 1.9996 \times 10^{-4}$$
> $$\text{Downtime}_c = (1.9996 \times 10^{-4})(525,600\text{ min/yr}) = 105.10\text{ min/yr}$$
>
> **Step 2. 1+1 redundant CPU pair availability and downtime.**
> $$U_{\text{pair}} = U_c^2 = (1.9996 \times 10^{-4})^2 = 3.9984 \times 10^{-8}$$
> $$A_{\text{pair}} = 1 - U_{\text{pair}} = 0.999999960$$
> $$\text{Downtime}_{\text{pair}} = (3.9984 \times 10^{-8})(525,600\text{ min/yr}) = 0.0210\text{ min/yr} \approx 1.26\text{ s/yr}$$
>
> **Step 3. Non-redundant I/O card availability and combined series system.**
> $$A_{\text{IO}} = \frac{120,000\text{ h}}{120,000\text{ h} + 4.0\text{ h}} = 0.9999667, \qquad U_{\text{IO}} = 3.3332 \times 10^{-5}$$
> $$\text{Downtime}_{\text{IO}} = (3.3332 \times 10^{-5})(525,600\text{ min/yr}) = 17.52\text{ min/yr}$$
> $$A_{\text{sys}} = A_{\text{pair}} \cdot A_{\text{IO}} = (0.999999960)(0.9999667) = 0.9999666$$
> $$\text{Downtime}_{\text{sys}} = (1 - 0.9999666)(525,600\text{ min/yr}) = 17.54\text{ min/yr}$$
>
> *(Sanity check: Over $99.8\%$ of the combined system downtime comes from the single non-redundant I/O card; critical loops require redundant I/O cards as well as redundant CPUs.)*
>
> > [!success] Answer
> > (a) Simplex CPU: $A = 0.999800$ (**$105.1\text{ min/yr}$** downtime).
> > (b) 1+1 Redundant CPU pair: $A = 0.99999996$ (**$0.021\text{ min/yr}$** downtime).
> > (c) Combined chain with single I/O card: $A = 0.999967$ (**$17.54\text{ min/yr}$** downtime, dominated by the single I/O card).

---

## 3. Industrial SCADA, remote telemetry (RTU/PLC), and industrial protocols

Consider a 120 km raw-water transmission pipeline or a provincial geothermal steamfield gathering network spanning rugged terrain. Booster pump stations, wellhead separators, and storage reservoirs sit kilometers apart, often powered by solar arrays with 72-hour battery banks and connected to the central dispatch room over licensed UHF radio, microwave links, or cellular VPNs. Running high-speed redundant fiber Ethernet for every pump is impossible, and wireless links drop out during typhoons. A **Supervisory Control and Data Acquisition (SCADA)** system is built specifically for this geographically dispersed, intermittent-communications world *(Boyer Ch. 1-4)*.

### 3.1 SCADA architecture: MTU, RTU, and store-and-forward telemetry

A SCADA system comprises four functional layers:
1. **Field Instrumentation (Level 0):** Pressure, flow, level, and valve-status devices at each remote site.
2. **Remote Terminal Unit (RTU) or Remote PLC (Level 1):** Ruggedized, low-power field computers rated for harsh temperatures ($-40\text{ to }+70\ ^\circ\text{C}$). Crucially, the RTU executes **local autonomous control** (such as pump start/stop on local tank level or local high-pressure trip) so the site stays safe even when the radio link to dispatch is down.
3. **Wide-Area Telemetry Network:** Licensed VHF/UHF radio, spread-spectrum microwave, fiber-optic rings, cellular LTE/5G, or satellite links.
4. **Master Terminal Unit (MTU) / SCADA Server (Level 2):** Central dispatch servers running HMI maps, alarm engines, and time-series historians.

Because remote radio and cellular links experience outages and bandwidth limits, modern SCADA architectures avoid naive continuous polling of every register. Instead, they rely on two telemetry mechanisms *(Boyer Ch. 5-7)*:
- **Report-by-Exception (RBE) / Unsolicited Reporting:** An RTU transmits data only when a process variable changes by more than a configured deadband (or when an alarm triggers), rather than resending unchanged values every second.
- **Time-Stamped Store-and-Forward (Sequence of Events, SOE):** When a communication link drops, the RTU buffers every analog trend and digital trip event locally with millisecond **GPS/NTP timestamps**. Once the link returns, the RTU backfills the central historian with zero data gaps and preserves the exact chronological sequence of faults across multiple sites.

> [!tip] Quick fact
> **DCS vs. SCADA core distinction:** A **DCS** is **process-driven** (high-speed, closed-loop regulatory control inside one plant over reliable local networks); **SCADA** is **event-driven and geographically dispersed** (supervisory monitoring over wide-area telemetry links that must survive communication outages using local RTU autonomy and store-and-forward buffering) *(Boyer; Liptak Vol. 2)*.

### 3.2 Industrial communication protocols

No single protocol fits every automation layer. Engineers select protocols by determinism, distance, diagnostics, and security requirements:

| Protocol | Physical / Transport Layer | Key Mechanism & Strengths | Typical Application |
|---|---|---|---|
| **Modbus RTU / TCP** | RS-485 serial (RTU) or Ethernet TCP port 502 (TCP) | Simple master-slave register poll; universal vendor support; **no native timestamps, no unsolicited RBE, no built-in encryption** | Local packaged skids, VFDs, power meters, legacy RTUs |
| **DNP3 (IEEE 1815)** | Serial or TCP/IP | Built for SCADA: native millisecond **time-stamped events**, **store-and-forward**, **Report-by-Exception**, and **Select-Before-Operate (SBO)** control confirmation | Electric utilities, water/wastewater, oil and gas pipelines |
| **IEC 60870-5-104** | Ethernet TCP/IP | European/international utility equivalent to DNP3 with timestamped telemetry | Grid substations and regional power dispatch (widely used in Asia/Europe) |
| **IEC 61850** | Substation Ethernet | Object-oriented substation automation; **GOOSE** peer-to-peer messages achieve $< 4\text{ ms}$ breaker-trip signaling | High-voltage power plant switchyards and protection relays |
| **PROFINET / EtherNet/IP** | Industrial Ethernet | Deterministic cyclic I/O exchange ($1\text{ to }10\text{ ms}$) with rich device diagnostics | Factory PLCs, motor control centers (MCCs), smart drives |
| **OPC UA (IEC 62541)** | TCP/IP (client-server & pub/sub) | Platform-independent information modeling with **X.509 certificate authentication and TLS encryption** | Secure OT-to-IT integration (Level 2/3 to Historian, MES, ERP) |

> [!info] Select-Before-Operate (SBO)
> **Select-Before-Operate** is a two-step command verification sequence used in utility SCADA protocols (DNP3, IEC 60870-5-104) before actuating high-consequence equipment such as a high-voltage circuit breaker or main pipeline isolation valve.
>
> The MTU first sends a **Select** message naming the target point; the RTU validates the point and replies with an exact echo confirmation; only then does the MTU transmit the **Operate** command within a strict timeout window. This prevents a single corrupted radio bit or stray command from inadvertently tripping a substation feeder.
>
> *(Boyer Ch. 6; IEEE 1815)*

### 3.3 Serial radio polling cycle time and bandwidth budgeting

On a shared half-duplex serial radio channel (where only one transmitter can key up at a time), the round-robin scan time $T_{\text{cycle}}$ across $N_{\text{RTU}}$ stations is governed by both bit transmission time and physical radio turnaround latency:

$$t_{\text{tx}} = \frac{B_{\text{frame}} \times b_{\text{byte}}}{R_{\text{baud}}}$$

$$t_{\text{RTU}} = t_{\text{req}} + t_{\text{resp}} + t_{\text{radio}} + t_{\text{proc}}, \qquad T_{\text{cycle}} = N_{\text{RTU}} \cdot t_{\text{RTU}}$$

where $B_{\text{frame}}$ is the frame size in bytes, $b_{\text{byte}}$ is the serial framing width (typically **$11\text{ bits/byte}$** for Modbus RTU: 1 start bit, 8 data bits, 1 parity bit, 1 stop bit), $R_{\text{baud}}$ is the baud rate ($\text{bits/s}$), $t_{\text{radio}}$ is the total radio key-up and turnaround delay per poll-response pair, and $t_{\text{proc}}$ is the RTU internal reply delay. As shown in Figure 3.1(b), radio turnaround overhead often dominates the cycle time far more than the baud rate itself.

![[ce-dcs-03-scada-polling-and-protocols.webp|580]]
*Figure 3.1: (a) Wide-area SCADA architecture connecting a central dispatch MTU over WAN telemetry to autonomous solar-powered field RTUs; (b) round-robin polling cycle time versus number of RTUs on a shared half-duplex radio channel at $9,600\text{ bps}$ and $19,200\text{ bps}$ with the radio turnaround overhead floor highlighted.*

> [!example] Worked Example 3. Wide-area SCADA radio polling cycle time
> A municipal water utility polls $N_{\text{RTU}} = 24$ remote pumping stations sequentially using **Modbus RTU** over a shared half-duplex **$9,600\text{ bps}$** UHF radio channel ($11\text{ bits/byte}$ framing). Each master poll request is $8\text{ bytes}$, and each RTU reply is $37\text{ bytes}$ (carrying $16$ holding registers = $32\text{ bytes}$ of process data plus $5\text{ bytes}$ of address, function, byte-count, and CRC overhead). Radio transmitter key-up and turnaround overhead totals $t_{\text{radio}} = 120\text{ ms}$ per poll-response pair, and RTU internal processing takes $t_{\text{proc}} = 25\text{ ms}$.
>
> (a) Compute the time required to poll one RTU and the total round-robin cycle time for all $24$ RTUs.
> (b) Determine whether the system meets a $5.0\text{ s}$ maximum update Service Level Agreement (SLA), and find the maximum number of RTUs this channel can support within $5.0\text{ s}$.
> (c) Calculate the useful payload channel efficiency (time spent transmitting the $32\text{ data bytes}$ divided by $t_{\text{RTU}}$).
>
> **Basis:** Half-duplex sequential polling with zero retries; $11\text{ bits/byte}$ on the wire, $8\text{ bits/byte}$ for raw payload content.
>
> **Step 1. Compute request and response transmission times.**
> $$t_{\text{req}} = \frac{8\text{ bytes} \times 11\text{ bits/byte}}{9,600\text{ bits/s}} = 0.009167\text{ s} = 9.17\text{ ms}$$
> $$t_{\text{resp}} = \frac{37\text{ bytes} \times 11\text{ bits/byte}}{9,600\text{ bits/s}} = 0.042396\text{ s} = 42.40\text{ ms}$$
>
> **Step 2. Compute per-RTU poll time and full 24-RTU cycle time.**
> $$t_{\text{RTU}} = 9.17\text{ ms} + 42.40\text{ ms} + 120.0\text{ ms} + 25.0\text{ ms} = 196.56\text{ ms}$$
> $$T_{\text{cycle}} = 24 \times 196.56\text{ ms} = 4,717.5\text{ ms} = 4.718\text{ s}$$
>
> **Step 3. Check SLA compliance and maximum RTU capacity.**
> Since $4.718\text{ s} \le 5.0\text{ s}$, the channel meets the SLA (with $282.5\text{ ms}$ margin).
> $$N_{\max} = \left\lfloor \frac{5,000\text{ ms}}{196.56\text{ ms/RTU}} \right\rfloor = \lfloor 25.44 \rfloor = 25\text{ RTUs}$$
>
> **Step 4. Compute useful payload efficiency.**
> $$t_{\text{payload}} = \frac{32\text{ bytes} \times 8\text{ bits/byte}}{9,600\text{ bits/s}} = 26.67\text{ ms}$$
> $$\eta_{\text{channel}} = \frac{26.67\text{ ms}}{196.56\text{ ms}} \times 100\% = 13.6\%$$
> *(Notice that $145\text{ ms}$, or $73.8\%$ of the channel time, is pure radio turnaround and RTU latency; doubling the baud rate to $19,200\text{ bps}$ would only cut $t_{\text{RTU}}$ by $13\%$!)*
>
> > [!success] Answer
> > (a) Per-RTU time is **$196.6\text{ ms}$**; total cycle time is **$4.72\text{ s}$**.
> > (b) **Meets** the $5.0\text{ s}$ SLA; channel supports up to **$25$ RTUs** maximum.
> > (c) Useful payload efficiency is **$13.6\%$** (radio turnaround dominates latency).

---

## 4. Human-Machine Interface (HMI), alarm management (ISA-18.2), and cybersecurity (IEC 62443)

Imagine sitting at a boiler-turbine control desk during a sudden feedwater pump trip. If the screen is covered in bright green pipes, spinning 3D animated pumps, and flashing red banners from 150 nuisance alarms firing within two minutes, the operator cannot distinguish the root-cause trip from secondary consequences. Major industrial accidents (including Three Mile Island in 1979, Milford Haven refinery in 1994, and Texas City in 2005) traced directly back to poor HMI ergonomics and **alarm floods** that blinded operators during critical upsets *(ANSI/ISA-18.2; ANSI/ISA-101)*.

### 4.1 High-Performance HMI design (ANSI/ISA-101)

Legacy HMIs mimicked P&ID drawings with saturated colors (bright red for running pumps, bright green for stopped pumps, animated flames) that flooded the operator's visual field with noise. **ANSI/ISA-101** replaces that clutter with **High-Performance HMI** principles grounded in human-factors engineering *(ANSI/ISA-101)*:

- **Grayscale normal state:** Under normal operation, pipes, vessels, and running equipment appear in muted grays and light desaturated fills. Saturated colors (red, yellow, magenta) are reserved **exclusively for abnormal states and active alarms**, so a fault pops out visually in under one second.
- **Analog context over raw numbers:** Raw digital readouts (`482.3 C`) force the operator to memorize limits. High-Performance HMIs pair numbers with **moving analog indicators** (horizontal/vertical bars showing the normal operating band and high/low alarm zones) and **embedded mini-trends (sparklines)** so the operator sees direction and rate of change immediately.
- **Four-level display hierarchy:**
  1. **Level 1 (Plant Overview):** KPI summary, critical trends, and alarm status for the entire operating area on one screen.
  2. **Level 2 (Area / Unit Control):** Primary operating display where the operator handles routine adjustments and upsets.
  3. **Level 3 (Equipment Detail):** Detailed view of a single compressor, heat exchanger, or valve group.
  4. **Level 4 (Diagnostic / Faceplate):** PID tuning parameters, interlock bypass status, and transmitter diagnostics.

### 4.2 Alarm management lifecycle and ISA-18.2 performance metrics

**ANSI/ISA-18.2** (harmonized internationally as **IEC 62682**) establishes a strict engineering rule: **an alarm is an audible and visible means of indicating an equipment malfunction, process deviation, or abnormal condition that requires a timely operator action** *(ANSI/ISA-18.2)*. If an event requires no operator action, it must be logged as a status message or journal entry, never as an alarm.

During **alarm rationalization**, engineers review every alarm tag to assign its priority, setpoint, deadband, on/off-delay timer (to eliminate **chattering alarms** that toggle rapidly across a noisy threshold), consequence of inaction, and documented operator response. During maintenance or known plant states (such as a shut-down boiler), **alarm shelving** (temporary, time-limited operator suppression) and **state-based suppression** (automatically hiding "Low Discharge Pressure" alarms on a pump that is intentionally turned off) prevent nuisance noise.

| ISA-18.2 Performance Metric (Per Operator Position) | Target (Manageable) | Maximum Acceptable | Unacceptable / Flood Indicator |
|---|---|---|---|
| **Annunciated alarms per day** | $\le 150$ | $300$ | $> 300\text{ alarms/day}$ |
| **Annunciated alarms per hour** | $\le 6$ | $12$ | $> 12\text{ alarms/hour}$ |
| **Annunciated alarms per 10 minutes** | $\le 1$ | $2$ | $> 10\text{ alarms in 10 min}$ (**Alarm Flood**) |
| **Percent of 10-min periods with $> 10$ alarms** | $< 1\%$ | $< 1\%$ | $\ge 1\%$ |
| **Priority distribution (3-tier system)** | **$\sim 80\%$ Low, $\sim 15\%$ Medium, $\sim 5\%$ High** | Close to 80/15/5 | High-priority inflation ($> 10\%$ High) |

> [!tip] Quick fact
> **ISA-18.2 Alarm Flood definition:** An alarm flood **begins** when an operator receives **more than 10 annunciated alarms in any 10-minute period** and **ends** only when the rate drops **below 5 alarms in a 10-minute period**. Target time spent in alarm flood is **$< 1\%$** *(ANSI/ISA-18.2)*.

![[ce-dcs-04-alarm-flood-and-hmi-layers.webp|580]]
*Figure 4.1: (a) Consecutive 10-minute alarm counts during a plant upset showing ISA-18.2 normal target ($1\text{ to }2$ per 10 min), flood entry ($> 10$ per 10 min), and flood exit ($< 5$ per 10 min); (b) comparison of ISA-18.2 priority distribution targets ($80\%/15\%/5\%$) against an unrationalized plant audit.*

> [!example] Worked Example 4. Auditing a DCS alarm log against ISA-18.2 targets
> A 24-hour alarm audit for a single power-plant DCS operator console records $864$ annunciated alarms: $432$ Low priority, $259$ Medium priority, and $173$ High priority. Out of the $144$ consecutive 10-minute periods in the 24-hour day, $9$ periods exceeded $10$ alarms.
>
> (a) Compute the average alarm rates per hour and per 10-minute period, and compare with ISA-18.2 targets.
> (b) Compute the percentage of 10-minute periods spent in alarm flood.
> (c) Compute the priority distribution and identify the two main alarm-system defects indicated by this audit.
>
> **Basis:** Standard ANSI/ISA-18.2 / IEC 62682 steady-state benchmarks ($144$ ten-minute periods per $24\text{ h}$ day).
>
> **Step 1. Compute average alarm rates.**
> $$\text{Rate}_{\text{day}} = 864\text{ alarms/day} \quad (\text{exceeds } 300\text{/day max by } 2.88\times)$$
> $$\text{Rate}_{\text{hour}} = \frac{864\text{ alarms}}{24\text{ h}} = 36.0\text{ alarms/h} \quad (\text{exceeds } 12\text{/h max by } 3.0\times)$$
> $$\text{Rate}_{\text{10 min}} = \frac{864\text{ alarms}}{144\text{ periods}} = 6.00\text{ alarms per 10 min} \quad (\text{exceeds } 1\text{ to }2\text{ target})$$
>
> **Step 2. Compute percentage of 10-minute periods in alarm flood.**
> $$\%\text{ Flood Periods} = \frac{9}{144} \times 100\% = 6.25\% \quad (\text{exceeds } < 1\%\text{ target})$$
>
> **Step 3. Compute alarm priority distribution.**
> $$\text{Low} = \frac{432}{864} \times 100\% = 50.0\%, \qquad \text{Medium} = \frac{259}{864} \times 100\% = 30.0\%, \qquad \text{High} = \frac{173}{864} \times 100\% = 20.0\%$$
>
> **Step 4. Diagnose defects.**
> 1. **Chronic overload and flooding:** Both average rate ($36\text{/h}$) and flood time ($6.25\%$) far exceed ANSI/ISA-18.2 limits *(Clause 5, pp. 26-37; Clause 16)*; typical root causes are un-rationalized alarms, chattering inputs, and missing state-based suppression.
> 2. **Priority inflation ("cry wolf" effect):** High-priority alarms represent $20\%$ instead of $\sim 5\%$, which trains operators to ignore urgent alerts.
>
> > [!success] Answer
> > (a) **$36.0\text{ alarms/h}$** and **$6.00\text{ alarms per 10 min}$** (fails ISA-18.2).
> > (b) **$6.25\%$** of periods in alarm flood (fails $< 1\%$ target).
> > (c) Priority split is **$50\%\text{ Low} / 30\%\text{ Medium} / 20\%\text{ High}$**, confirming both **chronic alarm overload/flooding** and **high-priority inflation**.

### 4.3 OT cybersecurity fundamentals (IEC 62443)

Corporate IT security prioritizes **Confidentiality, Integrity, Availability (CIA)** because leaking customer data is the worst outcome. Industrial Operational Technology (OT) inverts that priority to **Safety and Availability first, then Integrity, then Confidentiality**: rebooting a DCS controller mid-run to install a Tuesday software patch can trip a $500\text{ MW}$ generator or overpressure a boiler drum *(IEC 62443)*.

**IEC 62443** secures industrial control networks using **Defense-in-Depth**:
- **Zones and Conduits:** Group assets with similar security requirements into isolated **zones** (for example, Safety Zone, Control Zone, DMZ Zone) and restrict all inter-zone traffic through strictly firewalled **conduits** that allow only whitelisted ports and protocols.
- **Unidirectional Security Gateways (Hardware Data Diodes):** For high-consequence power plants and refineries, a fiber-optic **data diode** contains an LED transmitter on the OT side and a photodiode receiver on the IT side with **no physical return fiber**. Historian data flows outward to corporate ERP, while remote attack traffic is physically incapable of entering the control network.
- **SIS Isolation:** Safety PLCs must remain physically segmented from enterprise networks, with physical key-switches (Run / Program) locked in **Run** mode during plant operation so no remote network command can alter trip logic *(IEC 61511; IEC 62443)*.

---

## 5. Layers of Protection, Independent Protection Layers (IPL), and LOPA

Suppose a DCS cooling-water PID loop on an exothermic chemical reactor or a high-pressure steam separator fails because a transmitter drifts low or the controller locks up. The throttling globe valve closes, heat builds up inside the steel vessel, and internal pressure climbs rapidly toward the vessel's Maximum Allowable Working Pressure (MAWP). Relying on the same DCS that caused the upset to also stop the explosion violates basic safety engineering. Process plants therefore surround hazardous equipment with multiple concentric, independent barriers called **Layers of Protection** *(IEC 61511; Gruhn & Cheddie Ch. 2-3)*.

### 5.1 Concentric layers of protection and the independence rule

Moving outward from normal operation to post-incident mitigation, an industrial plant's protection layers fall into two groups: **prevention layers** (which stop a hazard from developing) and **mitigation layers** (which limit damage after a release occurs):

1. **Process Design (Inherently Safer Design):** Choosing non-flammable fluids, lower operating pressures, or smaller holdup volumes so the hazard is minimized at the source.
2. **Basic Process Control System (BPCS / DCS):** Continuous PID loops that keep pressure, temperature, level, and flow inside normal operating limits.
3. **Critical Alarms and Operator Intervention:** Independent high/low process alarms that alert a trained operator with enough time to take manual corrective action (such as opening a bypass or tripping a pump).
4. **Safety Instrumented System (SIS):** Dedicated, automatic safety logic that detects an unsafe threshold and drives the plant to a safe state (for example, closing emergency fuel valves) without human intervention *(Gruhn & Cheddie Ch. 4, pp. 47-59)*.
5. **Physical Relief Devices (Mitigation):** Mechanical Pressure Safety Valves (PSVs), relief valves, and rupture disks that open purely on fluid pressure without electricity or software.
6. **Physical Containment (Mitigation):** Dikes, bund walls, blast walls, and flare knock-out drums that contain released fluid.
7. **Plant and Community Emergency Response (Mitigation):** Firewater deluge, evacuation, and off-site emergency services.

> [!info] Independent Protection Layer (IPL)
> An **Independent Protection Layer (IPL)** is a device, system, or action capable of preventing a hazardous scenario from proceeding to its undesired consequence, independent of both the **initiating event** and **every other protection layer** credited for that scenario.
>
> To earn credit as an IPL in IEC 61511 / LOPA, a layer must satisfy four criteria: **Specificity** (designed to detect and prevent the exact hazard), **Independence** (no shared sensor, controller, power supply, or valve with the initiating cause or another IPL), **Dependability** (known, quantifiable Probability of Failure on Demand, $\text{PFD}$), and **Auditability** (regular proof testing and maintenance records).
>
> *(IEC 61511; CCPS LOPA Guidelines; Gruhn & Cheddie Ch. 3)*

> [!tip] Quick fact
> **BPCS vs. SIS physical separation rule:** Under **IEC 61511**, a BPCS (DCS) loop that is the **initiating cause** of an upset can **never** be credited as an IPL for that same scenario, and a **Safety Instrumented Function (SIF)** must use **separate sensors, a separate Safety PLC logic solver, and separate shutdown valves (XV / SDV)** from the BPCS so a single failure cannot disable both control and safety.

### 5.2 Layer of Protection Analysis (LOPA) and SIL allocation

**Layer of Protection Analysis (LOPA)** is a semi-quantitative risk assessment method that determines whether existing IPLs reduce a hazard's frequency below the company's **tolerable event frequency ($f_{\text{tol}}$)**, and if not, how much additional risk reduction a Safety Instrumented Function (SIF) must provide *(IEC 61511-3; Gruhn & Cheddie Ch. 3)*.

For a given initiating event with frequency $f_{\text{IE}}$ (events per year), $k$ independent protection layers with Probabilities of Failure on Demand $\text{PFD}_1, \text{PFD}_2, \dots, \text{PFD}_k$, and any applicable conditional modifiers $P_{\text{mod}}$ (such as probability of ignition or personnel occupancy in the blast zone), the **mitigated event frequency before adding the SIS** is:

$$f_{\text{ME,before SIS}} = f_{\text{IE}} \times \left(\prod_{i=1}^{k} \text{PFD}_i\right) \times P_{\text{mod}}$$

If $f_{\text{ME,before SIS}} > f_{\text{tol}}$, the gap must be closed by a Safety Instrumented Function whose maximum allowable $\text{PFD}_{\text{SIS}}$ and minimum required **Risk Reduction Factor ($\text{RRF}_{\text{req}}$)** are:

$$\text{PFD}_{\text{SIS,req}} = \frac{f_{\text{tol}}}{f_{\text{ME,before SIS}}}, \qquad \text{RRF}_{\text{req}} = \frac{1}{\text{PFD}_{\text{SIS,req}}} = \frac{f_{\text{ME,before SIS}}}{f_{\text{tol}}}$$

Typical industry LOPA credit limits for non-SIS IPLs (CCPS / IEC 61511 guidance):
- **BPCS control loop** (only when independent of the initiating cause): $\text{PFD} \ge 0.1$ (maximum $10\times$ credit).
- **Independent alarm + human operator response** (with $> 10\text{ to }20\text{ min}$ response time): $\text{PFD} \ge 0.1$ (maximum $10\times$ credit).
- **Mechanical Pressure Safety Valve (PSV)** (properly sized and regularly inspected): $\text{PFD} \approx 0.01$ ($100\times$ credit).

![[ce-dcs-05-lopa-protection-layers.webp|580]]
*Figure 5.1: (a) Concentric Layers of Protection around a hazardous industrial process showing typical IPL credits; (b) log-scale LOPA frequency-reduction waterfall for Worked Example 5 stepping down from initiating event frequency to the tolerable risk target.*

> [!example] Worked Example 5. LOPA calculation and required SIL allocation
> During a Hazard and Operability (HAZOP) study of a high-pressure thermal oil heater, engineers identify an over-temperature / vapor-release scenario caused by a **BPCS fuel-control loop failing wide open**, with an initiating event frequency of $f_{\text{IE}} = 0.2\text{ events/yr}$.
>
> The plant has the following independent safeguards and modifiers:
> - An independent high-temperature alarm with a documented operator manual shutdown procedure (credited as IPL 1 with $\text{PFD}_{\text{op}} = 0.1$).
> - A conditional modifier for ignition and personnel occupancy in the heater bay: $P_{\text{mod}} = 0.2$.
> - Note: A mechanical relief valve is not effective for rapid tube-wall overheating before rupture, so no PSV credit is taken.
> - Corporate tolerable risk frequency for a fatality-level consequence: $f_{\text{tol}} = 1.0 \times 10^{-5}\text{ events/yr}$.
>
> (a) Explain why the BPCS cannot be credited as an IPL in this calculation.
> (b) Compute the mitigated event frequency before installing a SIS.
> (c) Determine the required $\text{PFD}_{\text{SIS}}$, minimum Risk Reduction Factor ($\text{RRF}_{\text{req}}$), and target **Safety Integrity Level (SIL)** per IEC 61511.
>
> **Basis:** Independent LOPA probability multiplication; IEC 61511 low-demand SIL bands (Table in Section 6.1).
>
> **Step 1. Check BPCS independence.**
> Because the BPCS fuel-control loop is the **initiating cause** of the over-firing event, crediting the same BPCS as an IPL would double-count a failed system. Therefore, BPCS credit is $0$ (multiplier $= 1$).
>
> **Step 2. Compute mitigated event frequency before the SIS.**
> $$f_{\text{ME,before SIS}} = f_{\text{IE}} \times \text{PFD}_{\text{op}} \times P_{\text{mod}}$$
> $$f_{\text{ME,before SIS}} = (0.2\text{ /yr}) \times (0.1) \times (0.2) = 4.0 \times 10^{-3}\text{ /yr}$$
>
> **Step 3. Compute required SIS PFD, RRF, and target SIL.**
> $$\text{PFD}_{\text{SIS,req}} = \frac{f_{\text{tol}}}{f_{\text{ME,before SIS}}} = \frac{1.0 \times 10^{-5}\text{ /yr}}{4.0 \times 10^{-3}\text{ /yr}} = 2.5 \times 10^{-3}$$
> $$\text{RRF}_{\text{req}} = \frac{1}{2.5 \times 10^{-3}} = 400$$
> From IEC 61511 low-demand SIL bands, $\text{PFD}_{\text{avg}} \in [10^{-3}, 10^{-2})$ ($\text{RRF} \in (100, 1000]$) corresponds to **SIL 2**.
>
> *(Sanity check: Reaching SIL 2 requires not only landing inside the $10^{-3}\text{ to }10^{-2}$ band, but specifically achieving $\text{PFD}_{\text{avg}} \le 2.5 \times 10^{-3}$, or $\text{RRF} \ge 400$.)*
>
> > [!success] Answer
> > (a) The BPCS cannot be credited because it is the **initiating cause** (violates IPL independence).
> > (b) Mitigated event frequency before SIS is **$4.0 \times 10^{-3}\text{ /yr}$**.
> > (c) Required **$\text{PFD}_{\text{SIS}} \le 2.5 \times 10^{-3}$** (**$\text{RRF} \ge 400$**), which sets a **SIL 2** target for the Safety Instrumented Function.

---

## 6. Safety Instrumented Systems (SIS), IEC 61511, voting (MooN), and SIL verification

Walk up to the high-pressure fuel header of a modern utility boiler and look closely at the pressure taps. Instead of a single pressure transmitter wired to the DCS, you see **three separate pressure transmitters** bolted to three separate process root valves, wired in dedicated orange or red conduits back to a certified **Safety PLC** in a separate cabinet, which holds two 24 V DC solenoid valves energized to keep two heavy spring-return **Emergency Shutdown Valves (SDVs)** open. If two of the three transmitters read over-pressure, the Safety PLC drops power to the solenoids and the springs slam both valves shut. Every piece of that hardware exists to satisfy a quantitative functional safety target under **IEC 61511** (process industry sector, harmonized with **ANSI/ISA-84.00.01**) and **IEC 61508** (equipment manufacturers) *(IEC 61511; IEC 61508; Gruhn & Cheddie Ch. 4-8)*.

### 6.1 SIS, SIF, and Safety Integrity Level (SIL) bands

Precision in terminology prevents costly design errors:
- **SIS (Safety Instrumented System):** The entire physical safety hardware and software system (sensors, Safety PLC logic solver, final elements) protecting a unit. A single SIS often executes dozens of individual safety functions.
- **SIF (Safety Instrumented Function):** One specific loop protecting against one specific hazard (for example, "High-High Boiler Drum Pressure trips Fuel Gas SDVs"). **SIL applies to a SIF, not to a whole plant or a standalone transmitter.**
- **SIL (Safety Integrity Level):** A discrete integer scale from **SIL 1** (lowest) to **SIL 4** (highest) quantifying the required risk reduction of a SIF.

IEC 61511 separates SIFs into two operating modes:
- **Low-Demand Mode:** The safety function is demanded **no more than once per year** (typical of emergency shutdowns and boiler trips). Performance is measured by **Average Probability of Failure on Demand ($\text{PFD}_{\text{avg}}$)** and **Risk Reduction Factor ($\text{RRF} = 1 / \text{PFD}_{\text{avg}}$)**.
- **High-Demand or Continuous Mode:** Demanded more than once per year (typical of continuous machine guarding or rail signaling). Performance is measured by **Average Frequency of Dangerous Failure per Hour ($\text{PFH}$)**.

| Safety Integrity Level (SIL) | Low-Demand $\text{PFD}_{\text{avg}}$ Range | Equivalent Risk Reduction Factor ($\text{RRF} = 1/\text{PFD}_{\text{avg}}$) | High-Demand / Continuous $\text{PFH}$ ($\text{h}^{-1}$) | Typical Process Plant Application |
|---|---|---|---|---|
| **SIL 1** | $\ge 10^{-2}\text{ to }< 10^{-1}$ | $> 10\text{ to }\le 100$ | $\ge 10^{-6}\text{ to }< 10^{-5}$ | Minor equipment protection, standard utility interlocks |
| **SIL 2** | $\ge 10^{-3}\text{ to }< 10^{-2}$ | $> 100\text{ to }\le 1,000$ | $\ge 10^{-7}\text{ to }< 10^{-6}$ | Boiler BMS trips, fired heaters, high-pressure separators |
| **SIL 3** | $\ge 10^{-4}\text{ to }< 10^{-3}$ | $> 1,000\text{ to }\le 10,000$ | $\ge 10^{-8}\text{ to }< 10^{-7}$ | Exothermic chemical reactors, high-inventory toxic/flammable ESD |
| **SIL 4** | $\ge 10^{-5}\text{ to }< 10^{-4}$ | $> 10,000\text{ to }\le 100,000$ | $\ge 10^{-9}\text{ to }< 10^{-8}$ | Nuclear / rail signaling (avoided in process plants by redesigning the process) |

> [!tip] Quick fact
> **SIL 4 is almost never built in process plants:** Rather than trying to maintain a SIL 4 electronic loop ($\text{RRF} > 10,000$), IEC 61511 practice requires modifying the process design or adding an independent mechanical protection layer to bring the required SIF down to SIL 2 or SIL 3 *(Gruhn & Cheddie Ch. 4)*.

### 6.2 Failure-mode taxonomy, Diagnostic Coverage (DC), and Safe Failure Fraction (SFF)

Every hardware failure of a safety device falls into one of four rates ($\lambda$, in failures per hour, $\text{h}^{-1}$, or FITs where $1\text{ FIT} = 10^{-9}\text{ h}^{-1}$):

- **Safe failures ($\lambda_S = \lambda_{SD} + \lambda_{SU}$):** Failures that push the process into the safe state unnecessarily (causing a **spurious / nuisance trip** that interrupts production while keeping the plant safe).
- **Dangerous failures ($\lambda_D = \lambda_{DD} + \lambda_{DU}$):** Failures that prevent the SIF from tripping when a real hazard occurs.
  - **Dangerous Detected ($\lambda_{DD}$):** Caught automatically by built-in online diagnostics (for example, NAMUR NE43 out-of-range current $\le 3.6\text{ mA}$ or $\ge 21.0\text{ mA}$ from [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]]).
  - **Dangerous Undetected ($\lambda_{DU}$):** Hidden (covert) failures (such as a seized valve stem or frozen transmitter diaphragm) that remain invisible until either a real hazard occurs or a scheduled **proof test** uncovers them. **$\lambda_{DU}$ dominates $\text{PFD}_{\text{avg}}$.**

Two dimensionless hardware metrics summarize a device's diagnostic quality *(IEC 61508-2; Gruhn & Cheddie Ch. 6)*:

$$\text{DC} = \frac{\lambda_{DD}}{\lambda_{DD} + \lambda_{DU}} = \frac{\lambda_{DD}}{\lambda_D}, \qquad \text{SFF} = \frac{\lambda_S + \lambda_{DD}}{\lambda_S + \lambda_{DD} + \lambda_{DU}}$$

where **Diagnostic Coverage ($\text{DC}$)** is the fraction of dangerous failures caught by online diagnostics, and **Safe Failure Fraction ($\text{SFF}$)** is the fraction of total failures that are either safe or dangerously detected.

### 6.3 Hardware voting (MooN), Hardware Fault Tolerance (HFT), and common-cause failure ($\beta$)

In an **$M$-out-of-$N$ ($M\text{oo}N$)** voting group, $N$ redundant channels monitor the process and the SIF trips whenever at least $M$ channels vote to trip. The group's **Hardware Fault Tolerance** is:

$$\text{HFT} = N - M$$

which equals the number of dangerous channel failures the group can tolerate while still executing the safety trip. Every voting choice trades **safety** (low $\text{PFD}_{\text{avg}}$) against **process availability** (low **Spurious Trip Rate, $\text{STR}$**):

| Architecture | Trip Condition | $\text{HFT} = N - M$ | Simplified $\text{PFD}_{\text{avg}}$ (Low-Demand, with CCF $\beta$) | Safety ($\text{PFD}_{\text{avg}}$) | Spurious Trip Rate ($\text{STR}$) |
|---|---|---|---|---|---|
| **1oo1** | 1 of 1 trips | $0$ | $\frac{1}{2}\lambda_{DU} T_I$ | Baseline | Baseline ($\approx \lambda_S$) |
| **1oo2** | Either of 2 trips | $1$ | $\frac{1}{3}\big[(1-\beta)\lambda_{DU} T_I\big]^2 + \frac{1}{2}\beta\lambda_{DU} T_I$ | Very high safety | Worse ($\approx 2\lambda_S$, double nuisance trips) |
| **2oo2** | Both of 2 must trip | $0$ | $\lambda_{DU} T_I$ | Worse than 1oo1 ($2\times$ higher PFD) | Very low nuisance trips |
| **2oo3** | Any 2 of 3 trip | $1$ | $\big[(1-\beta)\lambda_{DU} T_I\big]^2 + \frac{1}{2}\beta\lambda_{DU} T_I$ | High safety (near 1oo2) | Very low nuisance trips (best overall balance) |

Here $T_I$ is the **proof-test interval** (hours, typically $8,760\text{ h} = 1\text{ yr}$), and **$\beta$** is the **Common-Cause Failure (CCF) factor** (typically $0.02\text{ to }0.10$, or $2\%\text{ to }10\%$): the fraction of failures that disable all redundant channels simultaneously due to a shared root cause (such as plugged impulse lines from dirty process fluid, lightning surge, calibration error by the same technician, or identical manufacturing defects).

Notice the mathematical structure of the 1oo2 and 2oo3 equations: because the independent-failure term is **squared** ($(\lambda_{DU} T_I)^2 \sim 10^{-4}$), it drops by two orders of magnitude under redundancy, so the **linear common-cause term** ($\frac{1}{2}\beta \lambda_{DU} T_I$) as a hard reliability floor! Reducing $\beta$ requires physical separation, diverse sensor technologies (for example, radar + DP level), and staggered maintenance.

### 6.4 Total SIF PFD summation and imperfect proof-test coverage (PTC)

A complete SIF consists of three subsystems in series: **Sensors**, **Logic Solver (Safety PLC)**, and **Final Elements (Solenoid + Actuator + Shutdown Valve)**. Because a failure of any one of these three blocks stops the trip, their PFDs add:

$$\text{PFD}_{\text{avg,SIF}} \approx \text{PFD}_{\text{avg,sensor}} + \text{PFD}_{\text{avg,logic}} + \text{PFD}_{\text{avg,final}}$$

In real plants, **final elements (shutdown valves) typically contribute $60\%\text{ to }80\%$ of total SIF $\text{PFD}_{\text{avg}}$**, sensors contribute $15\%\text{ to }30\%$, and the certified Safety PLC logic solver contributes $< 5\%$.

Furthermore, a real proof test rarely catches $100\%$ of hidden failure modes (for example, stroking a valve without a full bubble-tight seat leakage test misses worn seats). If a proof test has **Proof Test Coverage ($\text{PTC} < 1$)**, the fraction $(1 - \text{PTC})$ of dangerous undetected failures accumulates over the entire plant **mission time ($T_M$, typically $10\text{ to }20\text{ years}$)** rather than resetting every $T_I$ *(IEC 61508-6; Gruhn & Cheddie Ch. 8)*:

$$\text{PFD}_{\text{avg,1oo1,imperfect}} \approx \text{PTC}\left(\frac{\lambda_{DU} T_I}{2}\right) + (1 - \text{PTC})\left(\frac{\lambda_{DU} T_M}{2}\right)$$

![[ce-dcs-06-sil-voting-and-pfd-sawtooth.webp|580]]
*Figure 6.1: (a) Instantaneous $\text{PFD}(t)$ sawtooth over 5 years of annual proof testing comparing a perfect proof test ($\text{PTC} = 100\%$) against an imperfect test ($\text{PTC} = 80\%$) whose undetected latent failures drift upward over mission time; (b) subsystem $\text{PFD}_{\text{avg}}$ across 1oo1, 2oo2, 2oo3, and 1oo2 voting architectures showing how the $\beta = 5\%$ common-cause failure term sets a hard floor.*

> [!example] Worked Example 6. Complete SIF SIL verification and proof-test sensitivity
> Continuing Worked Example 5, an engineer must design a **SIL 2** Safety Instrumented Function with **$\text{PFD}_{\text{avg,SIF}} \le 2.5 \times 10^{-3}$** ($\text{RRF} \ge 400$) using an annual proof-test interval $T_I = 8,760\text{ h}$ ($1\text{ yr}$). Certified FMEDA hardware data are:
> - Temperature/pressure transmitter: $\lambda_{DU,s} = 0.6 \times 10^{-6}\text{ h}^{-1}$
> - SIL 3 certified Safety PLC logic solver: $\text{PFD}_{\text{logic}} = 1.5 \times 10^{-4}$
> - Emergency shutdown valve assembly (solenoid + actuator + SDV): $\lambda_{DU,v} = 2.0 \times 10^{-6}\text{ h}^{-1}$
> - Common-cause failure factor for redundant groups: $\beta = 0.05$ ($5\%$)
>
> (a) **Design A (Baseline simplex):** Compute $\text{PFD}_{\text{avg,SIF}}$, $\text{RRF}$, achieved SIL, and the valve's percentage share if all subsystems are 1oo1 (assuming perfect proof testing, $\text{PTC} = 100\%$).
> (b) **Design B (Redundant upgrade):** Recompute $\text{PFD}_{\text{avg,SIF}}$ and $\text{RRF}$ using **2oo3 sensors** and **1oo2 shutdown valves** (series block valves), and find what percentage of the 1oo2 valve PFD is due to common-cause failure.
> (c) **Proof-test coverage check:** If the single 1oo1 shutdown valve in Design A receives only an $80\%$ proof-test coverage ($\text{PTC} = 0.80$) over a $T_M = 15\text{ yr}$ ($131,400\text{ h}$) mission life, compute its actual $\text{PFD}_{\text{avg}}$.
>
> **Basis:** Simplified IEC 61508-6 low-demand equations; constant failure rates; $\lambda_{DD} \cdot \text{MTTR}$ negligible compared to $\lambda_{DU} T_I$.
>
> **Step 1. Evaluate Design A (1oo1 sensor, logic solver, 1oo1 valve).**
> $$\text{PFD}_{s,\text{1oo1}} = \frac{1}{2}(0.6 \times 10^{-6}\text{ h}^{-1})(8,760\text{ h}) = 2.628 \times 10^{-3}$$
> $$\text{PFD}_{v,\text{1oo1}} = \frac{1}{2}(2.0 \times 10^{-6}\text{ h}^{-1})(8,760\text{ h}) = 8.760 \times 10^{-3}$$
> $$\text{PFD}_{\text{SIF,A}} = 2.628 \times 10^{-3} + 1.50 \times 10^{-4} + 8.760 \times 10^{-3} = 1.154 \times 10^{-2}$$
> $$\text{RRF}_A = \frac{1}{1.154 \times 10^{-2}} = 86.7 \quad (\text{only SIL 1; fails } \text{RRF} \ge 400)$$
> $$\text{Valve share} = \frac{8.760 \times 10^{-3}}{1.154 \times 10^{-2}} \times 100\% = 75.9\%$$
>
> **Step 2. Evaluate Design B (2oo3 sensors, logic solver, 1oo2 valves, $\beta = 0.05$).**
> For 2oo3 sensors:
> $$\text{PFD}_{s,\text{2oo3}} = \big[(1 - 0.05)(0.6 \times 10^{-6})(8,760)\big]^2 + \frac{1}{2}(0.05)(0.6 \times 10^{-6})(8,760)$$
> $$\text{PFD}_{s,\text{2oo3}} = (4.993 \times 10^{-3})^2 + 1.314 \times 10^{-4} = 2.493 \times 10^{-5} + 1.314 \times 10^{-4} = 1.563 \times 10^{-4}$$
> For 1oo2 shutdown valves:
> $$\text{PFD}_{v,\text{1oo2}} = \frac{1}{3}\big[(1 - 0.05)(2.0 \times 10^{-6})(8,760)\big]^2 + \frac{1}{2}(0.05)(2.0 \times 10^{-6})(8,760)$$
> $$\text{PFD}_{v,\text{1oo2}} = \frac{1}{3}(1.6644 \times 10^{-2})^2 + 4.380 \times 10^{-4} = 9.234 \times 10^{-5} + 4.380 \times 10^{-4} = 5.303 \times 10^{-4}$$
> $$\text{CCF share of 1oo2 valve} = \frac{4.380 \times 10^{-4}}{5.303 \times 10^{-4}} \times 100\% = 82.6\%$$
> Total SIF PFD and RRF for Design B:
> $$\text{PFD}_{\text{SIF,B}} = 1.563 \times 10^{-4} + 1.50 \times 10^{-4} + 5.303 \times 10^{-4} = 8.367 \times 10^{-4}$$
> $$\text{RRF}_B = \frac{1}{8.367 \times 10^{-4}} = 1,195 \quad (\text{achieves SIL 3 PFD, exceeding SIL 2 target } \text{RRF} \ge 400)$$
>
> **Step 3. Imperfect proof-test sensitivity on the 1oo1 valve ($\text{PTC} = 0.80, T_M = 131,400\text{ h}$).**
> $$\text{PFD}_{v,\text{imp}} = (0.80)(8.760 \times 10^{-3}) + (0.20)\left[\frac{(2.0 \times 10^{-6})(131,400)}{2}\right]$$
> $$\text{PFD}_{v,\text{imp}} = 7.008 \times 10^{-3} + 2.628 \times 10^{-2} = 3.329 \times 10^{-2}$$
> $$\text{Degradation ratio} = \frac{3.329 \times 10^{-2}}{8.760 \times 10^{-3}} = 3.80\times\text{ worse than the ideal assumption}$$
>
> > [!success] Answer
> > (a) Design A: $\text{PFD}_{\text{avg}} = \mathbf{1.15 \times 10^{-2}}$ ($\text{RRF} = \mathbf{86.7}$, **SIL 1**, fails target); the single valve contributes **$75.9\%$** of total PFD.
> > (b) Design B: $\text{PFD}_{\text{avg}} = \mathbf{8.37 \times 10^{-4}}$ ($\text{RRF} = \mathbf{1,195}$, **meets SIL 2 target with SIL 3 margin**); common-cause failure accounts for **$82.6\%$** of the 1oo2 valve PFD.
> > (c) With $80\%$ proof-test coverage over 15 years, the 1oo1 valve PFD degrades by **$3.80\times$** to **$3.33 \times 10^{-2}$**.

---

## 7. Plant applications: Boiler Burner Management Systems (BMS), ESD, and Process Safety Time

Stand beside the main gas fuel train of a 100 ton/hr industrial water-tube boiler right before light-off. If a leaky fuel valve allowed unburned natural gas to pool inside the hot brick furnace and an operator struck the igniter without sweeping the firebox clean first, the resulting furnace explosion would blow out the boiler casing walls. Industrial boilers, fired heaters, and compressor trains rely on dedicated Safety Instrumented Systems, specifically **Burner Management Systems (BMS)** and **Emergency Shutdown (ESD)** systems, governed by codes such as **NFPA 85** *(NFPA 85; Liptak Vol. 2; Gruhn & Cheddie Ch. 11)*.

### 7.1 De-energize-to-Trip (DTT) vs. Energize-to-Trip (ETT) and Partial Stroke Testing

Recall fail-safe control valve action (FC / FO / FL) from [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]]. Process safety loops apply that same fail-safe principle to the electrical solenoid and logic output:

- **De-energize-to-Trip (DTT, standard for process ESD and BMS):** Under normal operation, the Safety PLC keeps the 24 V DC output energized to hold the solenoid valve open, supplying instrument air to keep a spring-return fail-closed (FC) fuel valve open. If a trip occurs, or if a wire breaks, a fuse blows, or plant power dies, the solenoid de-energizes, vents air to atmosphere, and the heavy spring slams the valve shut.
- **Energize-to-Trip (ETT, used for fire and gas deluge / suppression):** Used where an accidental release during a power failure would be hazardous or destructive (for example, discharging CO2 or foam fire-suppression deluge when a utility power breaker trips). ETT loops require continuous **line-monitoring diagnostics** (end-of-line resistors) and battery-backed power because a broken wire is a dangerous undetected failure.

Because emergency shutdown valves sit immobile in the wide-open position for months or years, stem corrosion or packing friction can weld them stuck. **Partial Stroke Testing (PST)** uses a smart digital valve positioner to briefly stroke a shutdown valve $10\%\text{ to }15\%$ closed while the plant remains online, verifying that the solenoid exhausts, the actuator moves, and the stem is not seized without interrupting process flow. PST increases diagnostic coverage and can extend full-shutdown proof-test intervals, though it never replaces full tight-shutoff proof testing during plant turnarounds *(Gruhn & Cheddie Ch. 8)*.

### 7.2 Boiler Burner Management System (BMS) per NFPA 85

**NFPA 85 (Boiler and Combustion Systems Hazards Code)** mandates strict physical and logical separation between the **Combustion Control System (CCS)** (the DCS PID loops that regulate fuel-to-air ratio and steam pressure) and the **Burner Management System (BMS)** (the dedicated Safety PLC that governs safe start-up, flame supervision, and Master Fuel Trip) *(NFPA 85)*:

1. **Mandatory Pre-Purge:** Before any igniter may energize, the BMS verifies that all fuel shutoff valves are proven closed (via limit switches), forced-draft and induced-draft fans are running, and airflow is held at **$\ge 25\%$ of full-load volumetric airflow** long enough to sweep at least **4 complete furnace and flue-gas-pass volume changes** (and at least 5 minutes for many multi-burner utility boilers).
2. **Double Block-and-Bleed Fuel Train:** Main fuel gas enters through two series spring-return fail-closed shutdown valves (**SDV-1** and **SDV-2**) with a normally open (fail-open, FO) **vent/bleed valve** tapped between them. During shutdown, both block valves close and the vent valve opens to atmosphere so any minor leakage past SDV-1 vents safely outdoors instead of accumulating in the furnace.
3. **Flame Scanners and Master Fuel Trip (MFT):** Dedicated UV/IR optical flame scanners (often wired in redundant 2oo3 or self-checking shutter configurations) continuously confirm flame presence. Loss of all flames, critically low boiler drum water level, loss of combustion airflow, or high furnace draft immediately latches a **Master Fuel Trip (MFT)** that de-energizes all fuel valves simultaneously and requires a full re-purge before restart.

> [!tip] Quick fact
> **NFPA 85 core numbers:** Pre-purge airflow must be **at least $25\%$ of full-load volumetric airflow** for at least **4 furnace volume changes** before ignition. Double block-and-bleed uses **two Fail-Closed (FC) block valves** in series plus **one Fail-Open (FO) vent valve** between them *(NFPA 85)*.

### 7.3 Process Safety Time (PSTime) vs. SIS Response Time

Even a SIL 3 loop fails to prevent an accident if it acts too slowly. Connecting directly to the sensor dead time $\theta$ and first-order lag $\tau$ derived in [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]], the total **SIS Response Time ($T_{\text{SIS}}$)** from hazard onset until the final element reaches its safe state must be strictly less than the **Process Safety Time ($\text{PST}$)**, the time elapsed from failure onset until the process crosses into a hazardous event (such as vessel rupture or relief valve lift):

$$T_{\text{SIS}} = t_{\text{sensor}} + t_{\text{logic}} + t_{\text{final}} < \text{PST}$$

In industrial engineering practice, designers target **$T_{\text{SIS}} \le 0.5\text{ to }0.75 \times \text{PST}$** to preserve safety margin against fouled thermowells, cold instrument air, or aging valve packing *(IEC 61511; Gruhn & Cheddie Ch. 10)*.

![[ce-dcs-07-bms-interlock-and-safety-time.webp|580]]
*Figure 7.1: (a) NFPA 85 gas-fired boiler double block-and-bleed fuel train controlled by an independent BMS Safety PLC; (b) Process Safety Time timeline for Worked Example 7 showing each response-time budget component and the remaining safety margin.*

> [!example] Worked Example 7. Process Safety Time verification and NFPA 85 boiler pre-purge
> **(a) Process Safety Time check:** A high-pressure steam header has a Process Safety Time of $\text{PST} = 12.0\text{ s}$ following a sudden downstream turbine trip. The over-pressure SIF consists of:
> - A pressure transmitter with impulse-line dead time $\theta = 0.80\text{ s}$ and first-order dynamic lag reaching its trip threshold in $2\tau = 2(1.50\text{ s}) = 3.00\text{ s}$.
> - A Safety PLC logic solver with total input-filter + scan + output latency of $t_{\text{logic}} = 0.15\text{ s}$.
> - An 8-inch spring-return shutdown valve whose solenoid exhaust and full closure stroke take $t_{\text{final}} = 4.20\text{ s}$.
>
> Compute total $T_{\text{SIS}}$, the remaining safety margin in seconds, and verify compliance with a $T_{\text{SIS}} \le 0.75\,\text{PST}$ design rule.
>
> **(b) NFPA 85 pre-purge duration:** An industrial water-tube boiler has a total furnace plus flue-gas-pass volume of $V_f = 180\text{ m}^3$ and a full-load combustion airflow of $Q_{\text{full}} = 24.0\text{ m}^3\text{/s}$. If the BMS conducts pre-purge at $30\%$ of full-load airflow, compute the minimum purge time required to achieve $4$ complete furnace volume changes.
>
> **Basis:** Additive worst-case SIS latency chain; NFPA 85 minimum 4-volume-change criterion at $\ge 25\%$ full-load airflow.
>
> **Step 1. Sum the SIS response time components and compare with PST.**
> $$T_{\text{SIS}} = \theta + 2\tau + t_{\text{logic}} + t_{\text{final}}$$
> $$T_{\text{SIS}} = 0.80\text{ s} + 3.00\text{ s} + 0.15\text{ s} + 4.20\text{ s} = 8.15\text{ s}$$
> $$\text{Margin} = \text{PST} - T_{\text{SIS}} = 12.0\text{ s} - 8.15\text{ s} = 3.85\text{ s}$$
> $$\frac{T_{\text{SIS}}}{\text{PST}} = \frac{8.15\text{ s}}{12.0\text{ s}} \times 100\% = 67.9\% \le 75\% \quad (\text{Compliant})$$
>
> **Step 2. Compute purge volumetric flowrate and 4-volume-change duration.**
> First verify NFPA 85 minimum airflow: $30\% \ge 25\%$ (compliant).
> $$Q_{\text{purge}} = 0.30 \times 24.0\text{ m}^3\text{/s} = 7.20\text{ m}^3\text{/s}$$
> $$t_{\text{1 change}} = \frac{V_f}{Q_{\text{purge}}} = \frac{180\text{ m}^3}{7.20\text{ m}^3\text{/s}} = 25.0\text{ s}$$
> $$t_{\text{purge,min}} = 4 \times 25.0\text{ s} = 100.0\text{ s} \approx 1.67\text{ min}$$
> *(Note: If the unit falls under NFPA 85 multi-burner utility boiler rules requiring a 5-minute floor in addition to 4 volume changes, the BMS timer must be set to $300\text{ s}$, the greater of the two minimums.)*
>
> > [!success] Answer
> > (a) **$T_{\text{SIS}} = 8.15\text{ s}$** with **$3.85\text{ s}$ margin** ($67.9\%$ of $\text{PST}$, compliant).
> > (b) Minimum 4-volume-change pre-purge duration is **$100.0\text{ s}$ ($1.67\text{ min}$)** at $7.20\text{ m}^3\text{/s}$ (or $300\text{ s}$ if a 5-minute multi-burner code floor governs).

---

## 8. Self-checks

> [!question]- 1. Why does the Purdue Model place an Industrial DMZ (Level 3.5) between Level 3 and Level 4 rather than simply putting a single firewall rule allowing ERP servers to query Level 1 DCS controllers directly?
> > [!success]- Answer
> > Direct routing from corporate IT (Level 4) into basic control (Level 1) exposes deterministic plant controllers to enterprise malware, broadcast storms, and unauthorized remote commands. Terminating all connections in the Level 3.5 DMZ (via historian mirrors, proxies, or unidirectional data diodes) prevents packets from traversing directly from IT to OT and isolates physical equipment safety from corporate network compromises.

> [!question]- 2. A DCS uses a 1+1 redundant controller pair ($A_{\text{pair}} = 0.9999999$) wired through a single non-redundant 24 V DC power supply ($A_{\text{PSU}} = 0.9995$). What is the approximate overall availability of the controller rack, and why?
> > [!success]- Answer
> > Because the single power supply is in **series** with the redundant CPU pair, $A_{\text{sys}} = A_{\text{pair}} \times A_{\text{PSU}} \approx 0.9995$. A single-point-of-failure component in series always caps system availability at its own availability, wasting the CPU redundancy investment unless the power supply is also made redundant (dual 24 V DC supplies on separate UPS feeds).

> [!question]- 3. A smart pressure transmitter has $\lambda_S = 1.2 \times 10^{-6}\text{ h}^{-1}$, $\lambda_{DD} = 1.4 \times 10^{-6}\text{ h}^{-1}$, and $\lambda_{DU} = 0.6 \times 10^{-6}\text{ h}^{-1}$. Compute its Diagnostic Coverage ($\text{DC}$) and Safe Failure Fraction ($\text{SFF}$).
> > [!success]- Answer
> > Total dangerous failure rate is $\lambda_D = 1.4 + 0.6 = 2.0 \times 10^{-6}\text{ h}^{-1}$.
> > $$\text{DC} = \frac{1.4}{2.0} = 0.70 = 70.0\%$$
> > $$\text{SFF} = \frac{1.2 + 1.4}{1.2 + 1.4 + 0.6} = \frac{2.6}{3.2} = 0.8125 = 81.25\%$$

> [!question]- 4. Why is DNP3 preferred over Modbus RTU for a 150 km electric-utility or water-pipeline SCADA network?
> > [!success]- Answer
> > Modbus RTU is a simple master-slave polling protocol with no native millisecond timestamps, no Report-by-Exception (unsolicited reporting), and no built-in store-and-forward buffering. DNP3 (IEEE 1815) supports time-stamped Sequence of Events (SOE), local RTU buffering during radio outages with automatic backfill upon reconnect, Report-by-Exception to save narrowband radio bandwidth, and Select-Before-Operate (SBO) command verification.

> [!question]- 5. Compare 1oo2 and 2oo3 voting for pressure transmitters with safe failure rate $\lambda_S = 1.5 \times 10^{-6}\text{ h}^{-1}$ per channel. Which architecture causes more nuisance plant trips, and what is the 1oo2 spurious trip rate per year?
> > [!success]- Answer
> > **1oo2** causes far more nuisance trips because a safe failure on *either* channel trips the plant: $\text{STR}_{\text{1oo2}} \approx 2\lambda_S = 3.0 \times 10^{-6}\text{ h}^{-1}$, or $3.0 \times 10^{-6} \times 8,760 = 0.0263\text{ trips/yr}$ ($\text{MTTFS} \approx 38.1\text{ yr}$). In **2oo3**, a single spurious sensor failure raises a maintenance alarm without tripping the unit (two channels must fail simultaneously to cause a spurious trip), so 2oo3 delivers both high safety and high plant availability.

> [!question]- 6. During a LOPA study, an engineer proposes using the same DCS level transmitter (LT-201) to drive both the normal BPCS level control loop and a SIL 2 High-High level shutdown trip. Why does IEC 61511 reject this design?
> > [!success]- Answer
> > Sharing LT-201 violates **IPL independence**. If LT-201 drifts low or its impulse tap plugs, the BPCS will open the inlet valve to flood the vessel (initiating event) while the SIS reads the exact same frozen low signal and fails to trip (common-cause failure disabling both control and safety simultaneously).

> [!question]- 7. Why does a boiler gas fuel train use two Fail-Closed (FC) block valves with a Fail-Open (FO) vent valve between them instead of a single large shutoff valve?
> > [!success]- Answer
> > A single shutoff valve can develop seat wear or debris leakage, allowing raw fuel gas to seep into a hot furnace during shutdown and create an explosive atmosphere. With double block-and-bleed, two independent FC block valves provide 1oo2 shutdown redundancy, and the FO vent valve opens the trapped cavity between them to atmospheric pressure so zero differential pressure remains to push gas across the second valve into the furnace.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Selecting between PLC, DCS, SCADA, and SIS
- **Spot it:** Scenario specifies geographic span (local skid vs. single plant vs. 100 km pipeline), loop type (discrete vs. continuous PID vs. emergency shutdown), or communication reliability.
- **3-Minute Steps:**
  1. Emergency hazard trip / SIL target -> **SIS** (independent Safety PLC, DTT fail-safe valves).
  2. Wide geographic dispersion ($> 5\text{ km}$) with radio/cellular telemetry -> **SCADA** (MTU + RTUs + DNP3/IEC 60870-5-104).
  3. Continuous plant with hundreds of analog PID loops and unified HMI/historian -> **DCS**.
  4. Fast discrete machine/packaging skid ($< 50\text{ ms}$ scan) -> **PLC**.
- **Traps & conventions:** Never put a SIL-rated shutdown inside the BPCS/DCS; SCADA is supervisory and relies on local RTU autonomy during link loss.
- **Sanity check:** Does the chosen platform match both the physical scan speed and the geographic span?

### Pattern 2: System availability ($A$) and redundancy downtime
- **Spot it:** Given $\text{MTBF}$ and $\text{MTTR}$ for single, series, or 1+1 redundant controllers/I/O cards; asks for availability or annual downtime in $\text{min/yr}$.
- **3-Minute Steps:**
  1. Compute unit unavailability: $U = \text{MTTR} / (\text{MTBF} + \text{MTTR})$.
  2. For 1+1 parallel redundant pair: $U_{\text{pair}} = U^2$, $A_{\text{pair}} = 1 - U^2$.
  3. For series blocks: $A_{\text{sys}} = \prod A_i$ (or $U_{\text{sys}} \approx \sum U_i$ when $U_i \ll 1$).
  4. Convert to annual downtime: $\text{Downtime} = U_{\text{sys}} \times 525,600\text{ min/yr}$ (or $\times 8,760\text{ h/yr}$).
- **Traps & conventions:** Watch units ($\text{h/yr}$ vs. $\text{min/yr}$); never forget that a single non-redundant power supply or I/O card in series dominates the total downtime.
- **Sanity check:** Adding parallel redundancy must decrease downtime by orders of magnitude; adding a series component must always increase downtime.

### Pattern 3: LOPA frequency reduction and SIL allocation
- **Spot it:** Given initiating event frequency $f_{\text{IE}}$, IPL PFD values (BPCS, operator alarm, PSV), conditional modifiers, and tolerable frequency $f_{\text{tol}}$; asks for required $\text{PFD}_{\text{SIS}}$, $\text{RRF}$, and target SIL.
- **3-Minute Steps:**
  1. Confirm every credited IPL is independent of the initiating event (drop BPCS if BPCS is the initiating cause!).
  2. Multiply: $f_{\text{ME,before SIS}} = f_{\text{IE}} \times \prod \text{PFD}_i \times P_{\text{mod}}$.
  3. Compute $\text{PFD}_{\text{SIS,req}} = f_{\text{tol}} / f_{\text{ME,before SIS}}$ and $\text{RRF}_{\text{req}} = 1 / \text{PFD}_{\text{SIS,req}}$.
  4. Map $\text{RRF}_{\text{req}}$ to SIL: $10\text{ to }100$ (SIL 1), $100\text{ to }1,000$ (SIL 2), $1,000\text{ to }10,000$ (SIL 3).
- **Traps & conventions:** Do not invert the ratio ($\text{RRF} > 1$, $\text{PFD} < 1$); never credit the failed initiating layer as an IPL.
- **Sanity check:** Each order-of-magnitude reduction ($0.1$) shifts the exponent by $-1$.

### Pattern 4: MooN $\text{PFD}_{\text{avg}}$ verification with $\beta$-factor and PTC
- **Spot it:** Given $\lambda_{DU}$ (in $\text{h}^{-1}$), proof-test interval $T_I$ (usually $8,760\text{ h}$), voting architecture (1oo1, 1oo2, 2oo2, 2oo3), common-cause $\beta$, and optionally $\text{PTC}$ + mission time $T_M$.
- **3-Minute Steps:**
  1. Convert $T_I$ to hours ($1\text{ yr} = 8,760\text{ h}$).
  2. Compute each subsystem $\text{PFD}_{\text{avg}}$ using the exact voting formula (include $\frac{1}{2}\beta\lambda_{DU} T_I$ for 1oo2 and 2oo3).
  3. Sum series subsystems: $\text{PFD}_{\text{SIF}} = \text{PFD}_{\text{sensor}} + \text{PFD}_{\text{logic}} + \text{PFD}_{\text{final}}$.
  4. Compute $\text{RRF} = 1 / \text{PFD}_{\text{SIF}}$ and compare against the exact required $\text{RRF}_{\text{req}}$ (not just the SIL band!).
- **Traps & conventions:** 2oo2 is **worse** for safety than 1oo1 ($\lambda_{DU} T_I$ vs. $\frac{1}{2}\lambda_{DU} T_I$); forgetting $\beta$ makes 1oo2/2oo3 appear unrealistically safe; $\text{PTC} < 1$ adds $(1-\text{PTC})\lambda_{DU} T_M / 2$.
- **Sanity check:** For 1oo2 and 2oo3 with $\beta = 0.05$, total $\text{PFD}_{\text{avg}}$ cannot fall below $5\%$ of the 1oo1 $\text{PFD}_{\text{avg}}$.

### Pattern 5: SCADA polling cycle and Process Safety Time (PST)
- **Spot it:** Given baud rate, byte counts, radio turnaround time, and number of RTUs (SCADA), or sensor lag/dead time + PLC scan + valve stroke time vs. PST (SIS).
- **3-Minute Steps:**
  1. SCADA: Use **$11\text{ bits/byte}$** for serial framing (start + 8 data + parity + stop), add $t_{\text{req}} + t_{\text{resp}} + t_{\text{radio}} + t_{\text{proc}}$, and multiply by $N_{\text{RTU}}$.
  2. PST: Sum $T_{\text{SIS}} = t_{\text{sensor}} + t_{\text{logic}} + t_{\text{final}}$ and verify $T_{\text{SIS}} < \text{PST}$ (target $\le 0.75\,\text{PST}$).
- **Traps & conventions:** Using $8\text{ bits/byte}$ instead of $11\text{ bits/byte}$ underestimates serial wire time by $27\%$; forgetting radio key-up delay causes huge errors.
- **Sanity check:** Radio turnaround ($100\text{ to }200\text{ ms}$) usually dominates narrowband SCADA polling; mechanical valve stroke time ($2\text{ to }10\text{ s}$) usually dominates SIS response time.

---

## Appendix A. Formula sheet

### Availability, redundancy, and SCADA telemetry
- **Steady-state availability and unavailability:**
  $$A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}, \qquad U = 1 - A = \frac{\text{MTTR}}{\text{MTBF} + \text{MTTR}}$$
- **Expected annual downtime:**
  $$\text{Downtime}_{\text{yr}} = U \times 8,760\text{ h/yr} = U \times 525,600\text{ min/yr}$$
- **Series and parallel (1+1 redundant) availability:**
  $$A_{\text{series}} = \prod_{i=1}^{k} A_i, \qquad U_{\text{1+1}} = U_1 U_2, \qquad A_{\text{1+1}} = 1 - U_1 U_2$$
- **Serial SCADA transmission and round-robin poll cycle:**
  $$t_{\text{tx}} = \frac{B_{\text{frame}} \times b_{\text{byte}}}{R_{\text{baud}}}, \qquad T_{\text{cycle}} = N_{\text{RTU}} (t_{\text{req}} + t_{\text{resp}} + t_{\text{radio}} + t_{\text{proc}})$$
  where $b_{\text{byte}} = 11\text{ bits/byte}$ (standard Modbus RTU 8N2/8E1 framing).

### LOPA, failure metrics, and IEC 61511 / IEC 61508 SIL verification
- **LOPA mitigated frequency and required Risk Reduction Factor:**
  $$f_{\text{ME,before SIS}} = f_{\text{IE}} \left(\prod_{i=1}^{k} \text{PFD}_i\right) P_{\text{mod}}, \qquad \text{PFD}_{\text{SIS,req}} = \frac{f_{\text{tol}}}{f_{\text{ME,before SIS}}}, \qquad \text{RRF} = \frac{1}{\text{PFD}_{\text{avg}}}$$
- **Diagnostic Coverage (DC) and Safe Failure Fraction (SFF):**
  $$\text{DC} = \frac{\lambda_{DD}}{\lambda_{DD} + \lambda_{DU}}, \qquad \text{SFF} = \frac{\lambda_S + \lambda_{DD}}{\lambda_S + \lambda_{DD} + \lambda_{DU}}$$
- **Hardware Fault Tolerance:** $\text{HFT} = N - M$ (for $M\text{oo}N$ voting).
- **Simplified low-demand $\text{PFD}_{\text{avg}}$ by voting architecture:**
  - **1oo1:** $\text{PFD}_{\text{avg}} \approx \frac{1}{2}\lambda_{DU} T_I$
  - **2oo2:** $\text{PFD}_{\text{avg}} \approx \lambda_{DU} T_I$
  - **1oo2:** $\text{PFD}_{\text{avg}} \approx \frac{1}{3}\big[(1-\beta)\lambda_{DU} T_I\big]^2 + \frac{1}{2}\beta\lambda_{DU} T_I$
  - **2oo3:** $\text{PFD}_{\text{avg}} \approx \big[(1-\beta)\lambda_{DU} T_I\big]^2 + \frac{1}{2}\beta\lambda_{DU} T_I$
- **Imperfect proof-test coverage (1oo1 over mission time $T_M$):**
  $$\text{PFD}_{\text{avg}} \approx \text{PTC}\left(\frac{\lambda_{DU} T_I}{2}\right) + (1 - \text{PTC})\left(\frac{\lambda_{DU} T_M}{2}\right)$$
- **Series SIF summation:**
  $$\text{PFD}_{\text{avg,SIF}} \approx \text{PFD}_{\text{avg,sensor}} + \text{PFD}_{\text{avg,logic}} + \text{PFD}_{\text{avg,final}}$$
- **Process Safety Time constraint and NFPA 85 pre-purge:**
  $$T_{\text{SIS}} = t_{\text{sensor}} + t_{\text{logic}} + t_{\text{final}} < \text{PST}, \qquad t_{\text{purge,min}} = \frac{4 V_f}{Q_{\text{purge}}} \quad (Q_{\text{purge}} \ge 0.25\,Q_{\text{full}})$$

---

## Appendix B. Board traps

1. **Treating "SIL 3 certified PLC" as a SIL 3 safety loop:** Buying a SIL 3 Safety PLC does not make the loop SIL 3. The entire series loop (sensors + logic + shutdown valves) must meet the target $\text{PFD}_{\text{avg}}$, architectural $\text{HFT}$ constraints, and systematic capability; the final shutdown valve typically dominates $60\%\text{ to }80\%$ of total $\text{PFD}_{\text{avg}}$.
2. **Crediting the BPCS as an IPL when the BPCS caused the upset:** In LOPA, an initiating cause cannot also be credited as an independent protection layer for the same scenario.
3. **Sharing a sensor or control valve between DCS and SIS:** Under IEC 61511, sharing field devices introduces common-cause failure and breaks layer independence.
4. **Assuming 2oo2 voting improves safety over 1oo1:** 2oo2 requires *both* channels to trip, which **doubles** $\text{PFD}_{\text{avg}}$ ($\lambda_{DU} T_I$ vs. $\frac{1}{2}\lambda_{DU} T_I$). 2oo2 reduces spurious trips at the direct expense of safety.
5. **Omitting the common-cause failure ($\beta$) term in 1oo2 and 2oo3 calculations:** Without $\frac{1}{2}\beta\lambda_{DU} T_I$, redundant $\text{PFD}_{\text{avg}}$ appears unrealistically tiny ($10^{-5}$), hiding the fact that CCF typically accounts for $70\%\text{ to }95\%$ of redundant subsystem PFD.
6. **Assuming $100\%$ proof-test coverage ($\text{PTC} = 1$):** Partial or incomplete proof tests leave $(1-\text{PTC})$ latent failures accumulating across the entire 10 to 20 year mission life $T_M$, often degrading $\text{PFD}_{\text{avg}}$ by $3\times\text{ to }5\times$.
7. **Forgetting a single-point-of-failure series component in a redundant DCS:** Adding a 1+1 redundant CPU pair cuts CPU downtime from $105\text{ min/yr}$ to $0.02\text{ min/yr}$, yet a single non-redundant I/O card or 24 V DC power supply in series brings downtime right back up to $17+\text{ min/yr}$.
8. **Using $8\text{ bits/byte}$ instead of $11\text{ bits/byte}$ on serial Modbus RTU links:** Asynchronous serial framing adds start, parity, and stop bits ($11\text{ bits/byte}$ on the wire), and radio key-up turnaround latency usually dwarfs raw bit transmission time.
9. **Confusing ISA-18.2 alarm flood entry ($> 10$ alarms/10 min) with normal target ($1\text{ to }2$ alarms/10 min):** Flood exit requires dropping below $5$ alarms per 10 minutes, and target time in flood is $< 1\%$.
10. **Applying corporate IT "CIA" security priorities to a live power plant:** In OT (IEC 62443), **Availability and Safety** come first; automated IT reboots or port scans can trip active controllers.
11. **Confusing De-energize-to-Trip (DTT) with Energize-to-Trip (ETT):** Process ESD and boiler fuel valves use DTT (power loss drives the valve to its safe closed state); fire deluge uses ETT with line-supervision diagnostics to prevent accidental discharge on power loss.
12. **Checking SIL PFD without checking Process Safety Time (PST):** A slow-stroking 12-inch shutdown valve or lagged thermowell can satisfy SIL 2 $\text{PFD}_{\text{avg}}$ on paper while failing to close before a vessel ruptures.

---

## Appendix C. Source index and figure specifications

### Source index

- **Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp & Francis J. Doyle III**, *Process Dynamics and Control* (4th ed., Wiley, 2016): Ch. 8 (pp. 123-139, feedback controllers, bumpless transfer, auto/manual tracking), Ch. 10 (pp. 160-174, process safety and process control), Ch. 17 (pp. 300-325, digital sampling, filtering, and control).
- **Bela G. Liptak (ed.)**, *Instrument Engineers' Handbook*, Vol. 2 (*Process Control and Optimization*, 4th ed., CRC Press): Ch. 4 (DCS architecture, marshalling, CPU scan budgets, redundancy), Ch. 5 (HMI and alarm management), Ch. 8 (safety systems and burner management).
- **Stuart A. Boyer**, *SCADA: Supervisory Control and Data Acquisition* (4th ed., ISA): Ch. 1-7 (MTU, RTU, wide-area telemetry, Report-by-Exception, store-and-forward, Modbus, DNP3, radio polling).
- **Paul Gruhn & Harry L. Cheddie**, *Safety Instrumented Systems: Design, Analysis, and Justification* (2nd ed., ISA): Ch. 3 (pp. 31-45, process control vs. safety control), Ch. 4 (pp. 47-59, protection layers), Ch. 5 (pp. 61-73, Safety Requirement Specifications), Ch. 6 (pp. 75-90, determining SIL), Ch. 8-12 (probabilistic evaluation, voting, field devices, functional testing).
- **International and Industrial Standards:** ANSI/ISA-95 (Purdue Model), ANSI/ISA-18.2-2016 / IEC 62682 (Clause 5, pp. 26-37, alarm lifecycle; Clause 16, performance metrics), ANSI/ISA-101 (high-performance HMI), IEC 61511 / ANSI/ISA-84.00.01 & IEC 61508 (functional safety, SIL bands, $\text{PFD}_{\text{avg}}$), IEC 62443 (OT cybersecurity zones, conduits, DMZ), IEEE 1815 (DNP3), IEC 61850 (substation automation), IEC 62541 (OPC UA), and NFPA 85 (boiler BMS pre-purge and double block-and-bleed).
- **Related vault packs:** [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]] (4 to 20 mA loops, HART/Fieldbus, sensor lag $\tau$ and dead time $\theta$, fail-safe valve action FC/FO/FL), [[Modeling, stability & PID controllers]] (PID algorithms, anti-windup, closed-loop stability), [[Control systems]].

### Figure specifications

| Figure | File | Visual content |
|---|---|---|
| Figure 1.1 | `ce-dcs-01-purdue-hierarchy-and-comparison.webp` | Two-panel diagram: (a) ISA-95 / Purdue hierarchy Levels 0 to 5 with Level 3.5 Industrial DMZ and independent IEC 61511 SIS lane; (b) log-log operating map of geographic span vs. cycle time for PLC, SIS, DCS, and SCADA. |
| Figure 2.1 | `ce-dcs-02-dcs-redundancy-and-availability.webp` | Two-panel diagram: (a) dual-redundant DCS architecture (separate PSUs, active/standby CPUs with sync link, dual Ethernet highway, I/O bus); (b) annual downtime vs. MTTR curve comparing simplex CPU, 1+1 CPU pair, and single non-redundant I/O bottleneck. |
| Figure 3.1 | `ce-dcs-03-scada-polling-and-protocols.webp` | Two-panel diagram: (a) wide-area SCADA architecture (MTU, WAN telemetry, autonomous field RTUs, protocol summary); (b) round-robin radio polling cycle time vs. number of RTUs at $9,600\text{ bps}$ and $19,200\text{ bps}$ with radio overhead floor and 5.0 s SLA line. |
| Figure 4.1 | `ce-dcs-04-alarm-flood-and-hmi-layers.webp` | Two-panel chart: (a) 10-minute alarm rate timeline during an upset showing ISA-18.2 normal target, flood entry ($>10$), and flood exit ($<5$); (b) ISA-18.2 priority distribution (80/15/5) vs. audited plant (50/30/20). |
| Figure 5.1 | `ce-dcs-05-lopa-protection-layers.webp` | Two-panel diagram: (a) concentric Layers of Protection onion with typical IPL credits; (b) log-scale LOPA frequency-reduction waterfall for Worked Example 5 reaching $f_{\text{tol}} = 10^{-5}\text{ /yr}$. |
| Figure 6.1 | `ce-dcs-06-sil-voting-and-pfd-sawtooth.webp` | Two-panel plot: (a) 5-year instantaneous $\text{PFD}(t)$ sawtooth comparing $\text{PTC} = 100\%$ vs. $\text{PTC} = 80\%$; (b) log-scale subsystem $\text{PFD}_{\text{avg}}$ across 1oo1, 2oo2, 2oo3, and 1oo2 with the $\beta = 5\%$ common-cause floor highlighted. |
| Figure 7.1 | `ce-dcs-07-bms-interlock-and-safety-time.webp` | Two-panel diagram: (a) NFPA 85 gas-fired boiler double block-and-bleed fuel train with independent BMS Safety PLC; (b) Process Safety Time budget bar chart for Worked Example 7 ($T_{\text{SIS}} = 8.15\text{ s}$ vs. $\text{PST} = 12.0\text{ s}$). |
