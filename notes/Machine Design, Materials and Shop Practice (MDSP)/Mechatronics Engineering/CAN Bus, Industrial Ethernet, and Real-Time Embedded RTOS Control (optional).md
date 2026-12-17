---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "CAN Bus, Industrial Ethernet, and Real-Time Embedded RTOS Control (optional)"
subtopic:
  - "Controller Area Network (CAN 2.0 and CAN FD) physical and data-link layers"
  - "Deterministic Industrial Ethernet (EtherCAT, PROFINET IRT, and TSN) and precision clock synchronization"
  - "Real-Time Operating System (RTOS) kernel internals, exact scheduling analysis, and shared-resource protocols"
concepts:
  - ISO 11898-2 high-speed CAN differential signaling, recessive vs. dominant states, 120-ohm termination, round-trip propagation delay, and bit-time quantum segmentation
  - non-destructive bitwise arbitration (CSMA/CR with AMP), CAN 2.0A/2.0B frame overhead, NRZ bit stuffing, worst-case frame length, error confinement, CAN FD dual bit rates, and CANopen/J1939
  - CAN non-preemptive worst-case response-time analysis (Davis et al. 2007)
  - EtherCAT processing-on-the-fly logical ring architecture, ESC forwarding delay, Working Counter (WKC), PROFINET RT vs. IRT, and IEEE 802.1Qbv Time-Sensitive Networking (TSN)
  - IEEE 1588v2 Precision Time Protocol (PTP) four-timestamp offset and path-delay calculation, link asymmetry error, crystal drift budgets, and EtherCAT Distributed Clocks (DC)
  - RTOS kernel internals, Task Control Blocks (TCBs), stack allocation, four-state task lifecycle, ARM Cortex-M PendSV context switching, SysTick overhead, and deferred ISR processing
  - formal real-time scheduling, Liu-Layland RMA sufficiency vs. exact Response-Time Analysis (RTA), Deadline-Monotonic (DM) assignment, and Earliest Deadline First (EDF) overload behavior
  - unbounded priority inversion, Priority Inheritance Protocol (PIP), Immediate Priority Ceiling Protocol (IPCP) blocking bounds and deadlock freedom, and lock-free SPSC ring buffers
sources:
  - "ISO 11898-1:2015, Road vehicles - Controller area network (CAN) - Part 1: Data link layer and physical signalling"
  - "ISO 11898-2:2016, Road vehicles - Controller area network (CAN) - Part 2: High-speed medium access unit"
  - "R.I. Davis, A. Burns, R.J. Bril, and J.J. Lukkien, Controller Area Network (CAN) schedulability analysis: Refuted, revisited and revised, Real-Time Systems, Vol. 35, No. 3, pp. 239-272 (2007)"
  - "IEC 61158 and IEC 61784-2, Industrial communication networks - Fieldbus specifications and Real-Time Ethernet profiles (EtherCAT, PROFINET IRT)"
  - "IEEE Std 1588-2019 (PTPv2.1), IEEE Standard for a Precision Clock Synchronization Protocol for Networked Measurement and Control Systems, and IEEE 802.1Qbv-2015 (TSN Time-Aware Shaper)"
  - "G.C. Buttazzo, Hard Real-Time Computing Systems: Predictable Scheduling Algorithms and Applications (3rd ed., Springer, 2011), Ch. 1, 2, 4, and 7"
  - "J.W.S. Liu, Real-Time Systems (Prentice Hall, 2000), Ch. 6 and 8"
  - "J.J. Labrosse, MicroC/OS-II: The Real-Time Kernel (2nd ed., CMP Books, 2002) and R. Barry, Mastering the FreeRTOS Real Time Kernel (2024)"
status: unread
board-subject: MD
tags:
  - mechatronics
  - can-bus
  - industrial-ethernet
  - ethercat
  - profinet
  - rtos
  - real-time-control
  - optional
  - reading-pack
semester: 4th Year - 1st Semester
needs:
  - "[[Digital logic, microcontrollers & PLCs]]"
---

# CAN Bus, Industrial Ethernet, and Real-Time Embedded RTOS Control (optional)

> [!abstract] Overview
> - **Section 1** develops the ISO 11898-2 high-speed CAN physical layer, contrasting recessive and dominant differential states, deriving maximum bus length from round-trip propagation delay, and configuring bit-time quanta and oscillator tolerances (Worked Example 1).
> - **Section 2** analyzes CAN 2.0A/2.0B framing, non-destructive bitwise arbitration, worst-case NRZ bit stuffing, fault confinement counters, CAN FD dual-rate payloads, and non-preemptive CAN response-time analysis (Worked Example 2).
> - **Section 3** examines deterministic Industrial Ethernet protocols under IEC 61158 and IEEE 802.1Qbv, comparing EtherCAT on-the-fly ring processing, PROFINET IRT time-slicing, and TSN gate scheduling (Worked Example 3).
> - **Section 4** derives precision clock synchronization via IEEE 1588v2 PTP four-timestamp exchanges and EtherCAT Distributed Clocks, quantifying path-asymmetry error and crystal drift budgets for multi-axis motion (Worked Example 4).
> - **Section 5** opens the RTOS kernel beneath the firmware patterns introduced in [[Digital logic, microcontrollers & PLCs]], detailing Task Control Blocks, stack sizing, ARM Cortex-M `PendSV` context switching, and worst-case interrupt-to-task dispatch latency (Worked Example 5).
> - **Section 6** extends Rate-Monotonic scheduling from the Liu-Layland utilization bound to exact fixed-point Response-Time Analysis (RTA), Deadline-Monotonic (DM) priorities, and Earliest Deadline First (EDF) overload behavior (Worked Example 6).
> - **Section 7** quantifies shared-resource blocking under Priority Inheritance (PIP) and the Immediate Priority Ceiling Protocol (IPCP), proving deadlock freedom and introducing lock-free SPSC ring buffers (Worked Example 7).
> - **Section 8** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Authoritative international communication standards and real-time systems textbooks cited by section or chapter: ISO 11898-1:2015 and ISO 11898-2:2016 *(ISO 11898-1; ISO 11898-2)*; R.I. Davis, A. Burns, R.J. Bril, and J.J. Lukkien, *Real-Time Systems* 35(3), 2007 *(Davis et al. 2007)*; IEC 61158 and IEC 61784-2 *(IEC 61158)*; IEEE Std 1588-2019 *(IEEE 1588)*; IEEE 802.1Qbv-2015 *(IEEE 802.1Qbv)*; G.C. Buttazzo, *Hard Real-Time Computing Systems* (3rd ed., Springer, 2011) *(Buttazzo Ch. n)*; J.W.S. Liu, *Real-Time Systems* (Prentice Hall, 2000) *(Liu Ch. n)*; and R. Barry, *Mastering the FreeRTOS Real Time Kernel* (2024) *(Barry Ch. n)*.

**How to read this pack.** Sections 1 and 2 cover deterministic serial networking over CAN and CAN FD. Sections 3 and 4 scale up to $100\text{ Mbps}$ Industrial Ethernet and nanosecond clock synchronization for multi-axis machinery. Sections 5 through 7 move inside the embedded controller to quantify RTOS kernel latency, exact task schedulability, and mutex blocking bounds. This is an optional advanced mechatronics module outside the core board curriculum, written to connect undergraduate automation concepts directly to industrial motion-control and automotive ECU design.

**Assumed background.** Familiarity with RS-485 differential signaling, $120\ \Omega$ bus termination, bare-metal superloops vs. RTOS tasks, qualitative priority inversion, and the ISA-95 automation pyramid from [[Digital logic, microcontrollers & PLCs]], plus the Liu-Layland Rate-Monotonic utilization bound $U = \sum (C_i / T_i) \le n(2^{1/n} - 1)$ and ADC/PWM hardware timers from [[Mechatronic architecture & interfacing]].

## 1. CAN physical layer, differential signaling, and bit-timing budgets

Open the wiring harness of a hydraulic excavator, an electric vehicle battery pack, or a six-axis industrial robot arm, and you will find a single twisted copper pair carrying green (`CAN_L`) and yellow (`CAN_H`) wires linking dozens of microcontrollers. That pair runs right past high-current inverter cables and starter solenoids that would corrupt single-ended UART signals within centimeters. A Controller Area Network (CAN) bus survives that noise by combining balanced differential signaling with a wired-AND physical layer that lets two transmitters speak simultaneously without damaging each other or wasting bus bandwidth *(ISO 11898-2; Bolton Ch. 15)*.

### 1.1 Differential voltage levels, termination, and wired-AND physics

Unlike RS-485, where a single active transmitter drives the pair in both polarities while all other nodes stay high-impedance, a high-speed CAN transceiver (ISO 11898-2) actively drives only one logic state and releases the bus for the other *(ISO 11898-2)*:

> [!info] Dominant and Recessive States
> A **recessive bit (logic `1`)** leaves both `CAN_H` and `CAN_L` idling near $2.5\text{ V}$ through internal transceiver biasing, giving a differential voltage $V_{\text{diff}} = V_{\text{CAN\_H}} - V_{\text{CAN\_L}} \approx 0\text{ V}$ (recognized as recessive when $V_{\text{diff}} \le 0.5\text{ V}$). A **dominant bit (logic `0`)** actively pulls `CAN_H` up to $\approx 3.5\text{ V}$ and `CAN_L` down to $\approx 1.5\text{ V}$ to produce $V_{\text{diff}} \approx +2.0\text{ V}$ (recognized as dominant when $V_{\text{diff}} \ge 0.9\text{ V}$).
>
> Because any single node driving dominant overrides every other node releasing to recessive, the physical bus behaves as a hardware **wired-AND gate**: the bus reads logic `0` whenever at least one node transmits `0`, and logic `1` only when every node transmits `1`.
>
> *(ISO 11898-2)*

Just as on RS-485 in [[Digital logic, microcontrollers & PLCs]], the twisted pair has a characteristic impedance of $Z_0 = 120\ \Omega$. Placing one **$120\ \Omega$ termination resistor** at each physical end of the main trunk absorbs travelling voltage waves and eliminates ringing reflections. With both ends terminated in parallel, a powered-off healthy CAN bus measures **$60\ \Omega$** between `CAN_H` and `CAN_L` on a digital multimeter. A reading of $120\ \Omega$ indicates one missing terminator or a broken trunk wire, while an open circuit means both terminators are missing. Stub drops branching off the main trunk to individual nodes must stay short (under $0.3\text{ m}$ at $1\text{ Mbps}$) because unterminated stubs create local impedance mismatches that distort bit edges *(ISO 11898-2)*.

> [!tip] Quick fact
> On a powered-off ISO 11898-2 CAN bus, measuring resistance between `CAN_H` and `CAN_L` gives **$60\ \Omega$** (two $120\ \Omega$ end terminators in parallel). Reading $120\ \Omega$ immediately diagnoses a single missing terminator or an open trunk wire *(ISO 11898-2)*.

### 1.2 Round-trip propagation delay and maximum cable length

Why can a $125\text{ kbps}$ CAN bus stretch $500\text{ m}$ across a factory floor, whereas a $1\text{ Mbps}$ CAN bus hits a physical wall near $40\text{ m}$? The answer is **bitwise arbitration** (Section 2). Every transmitting node must sample the bus state *during the same bit time* in which it transmitted a bit, after its signal has travelled to the farthest node on the cable and that farthest node's dominant response has travelled all the way back *(ISO 11898-1)*.

With cable signal velocity $v_p \approx 2.0 \times 10^8\text{ m/s}$ (propagation delay $\approx 5\text{ ns/m}$ in standard twisted pair) and one-way transceiver plus controller loop delay $t_{\text{txrx}}$ (typically $100\text{--}200\text{ ns}$), the minimum required round-trip propagation window is:

$$t_{\text{prop,min}} = 2\left(\frac{L}{v_p} + t_{\text{txrx}}\right)$$

At $1\text{ Mbps}$, one entire bit lasts only $T_{\text{bit}} = 1000\text{ ns}$. Subtracting transceiver delays leaves barely $400\text{ ns}$ of round-trip wire flight time ($200\text{ ns}$ one way). That flight time caps $L$ at roughly $40\text{ m}$.

### 1.3 Bit-time quantum segmentation and oscillator tolerance

Every CAN controller divides a nominal bit time $T_{\text{bit}} = 1 / f_{\text{bit}}$ into an integer number of **time quanta** ($t_q$), derived from the peripheral clock $f_{\text{clk}}$ via a Baud Rate Prescaler ($\text{BRP}$) *(ISO 11898-1)*:

$$t_q = \frac{\text{BRP}}{f_{\text{clk}}}, \qquad \text{NBT} = \frac{T_{\text{bit}}}{t_q} = \text{Sync\_Seg} + \text{Prop\_Seg} + \text{Phase\_Seg1} + \text{Phase\_Seg2}$$

Each nominal bit time ($\text{NBT}$, typically $8\text{ to }25\ t_q$) contains four sequential segments:
1. **`Sync_Seg` (fixed at $1\ t_q$):** Expected window where signal edges arrive for hard synchronization (on Start-of-Frame) and resynchronization.
2. **`Prop_Seg` ($1\text{ to }8\ t_q$):** Absorbs the physical round-trip delay $t_{\text{prop,min}}$, so $\text{Prop\_Seg} \ge \lceil t_{\text{prop,min}} / t_q \rceil$.
3. **`Phase_Seg1` ($1\text{ to }8\ t_q$):** Buffer before the **Sample Point** that can be lengthened during resynchronization.
4. **`Phase_Seg2` ($1\text{ to }8\ t_q$):** Buffer after the Sample Point that can be shortened during resynchronization.

The controller reads the bus voltage at the boundary between `Phase_Seg1` and `Phase_Seg2`. That boundary sets the **Sample Point** percentage (CANopen CiA 301 recommends $87.5\%$):

$$\text{SP} = \frac{1 + \text{Prop\_Seg} + \text{Phase\_Seg1}}{\text{NBT}} \times 100\%$$

To correct clock frequency mismatch between nodes without a shared clock wire, the controller shifts `Phase_Seg1` or `Phase_Seg2` by at most the **Synchronization Jump Width** ($\text{SJW} \le \min(4, \text{Phase\_Seg2})$). Because CAN bit stuffing guarantees a bus edge at least every $10\text{ bit times}$ during resynchronization and requires phase accuracy across up to $13\text{ bit times}$ between edges in worst-case error frames, ISO 11898-1 bounds the allowable oscillator frequency tolerance $\Delta f / f$ by *(ISO 11898-1)*:

$$\frac{\Delta f}{f} \le \min\left(\frac{\text{SJW}}{20\,\text{NBT}},\; \frac{\min(\text{Phase\_Seg1},\,\text{Phase\_Seg2})}{2\left(13\,\text{NBT} - \text{Phase\_Seg2}\right)}\right)$$

![[can-rtos-01-can-physical-bit-timing.webp|480]]
*Left: ISO 11898-2 differential bus voltage levels showing recessive (logic 1, 0 V diff) and dominant (logic 0, +2.0 V diff) states. Right: 16-quantum bit-time segmentation and 87.5% sample point for Worked Example 1. Drawn from ISO 11898-1 and ISO 11898-2.*

> [!tip] Quick fact
> Cheap internal RC oscillators ($\pm 1\%$ to $\pm 2\%$ drift) almost always violate the ISO 11898-1 tolerance bound at $500\text{ kbps}$ and $1\text{ Mbps}$. Production CAN nodes use quartz crystals ($\pm 30\text{ to }\pm 50\text{ ppm}$) or ceramic resonators ($\pm 0.3\%$) *(ISO 11898-1)*.

> [!example] Worked Example 1. CAN Bus Bit-Timing Configuration, Maximum Cable Length, and Oscillator Tolerance
> A mobile hydraulic controller runs a $500\text{ kbps}$ ISO 11898-2 CAN bus over $L = 60\text{ m}$ of twisted-pair cable ($v_p = 2.0 \times 10^8\text{ m/s}$). Each node uses a microcontroller with a $f_{\text{clk}} = 40\text{ MHz}$ CAN peripheral clock and a transceiver with a one-way loop delay of $t_{\text{txrx}} = 150\text{ ns}$. Using $\text{BRP} = 5$ and targeting the CiA 301 recommended sample point of $87.5\%$, determine: (a) the bit time $T_{\text{bit}}$, time quantum $t_q$, and total quanta $\text{NBT}$; (b) the minimum `Prop_Seg`, segment allocation (`Sync_Seg`, `Prop_Seg`, `Phase_Seg1`, `Phase_Seg2`, `SJW`), and exact sample point; (c) the maximum allowable oscillator frequency tolerance $\Delta f / f$; and (d) the maximum cable length supported by the chosen `Prop_Seg`. *(Adapted from ISO 11898-1 and CiA 301)*
>
> **Basis.** Nominal bit timing with $\text{Sync\_Seg} = 1\ t_q$; worst-case transceiver loop delay symmetric on transmit and receive; cable propagation delay $5\text{ ns/m}$.
>
> **Step 1. Compute bit time, time quantum, and number of time quanta.**
> $$T_{\text{bit}} = \frac{1}{500{,}000\text{ bits/s}} = 2.0 \times 10^{-6}\text{ s} = 2000\text{ ns}$$
> $$t_q = \frac{\text{BRP}}{f_{\text{clk}}} = \frac{5}{40 \times 10^6\text{ Hz}} = 125\text{ ns}$$
> $$\text{NBT} = \frac{T_{\text{bit}}}{t_q} = \frac{2000\text{ ns}}{125\text{ ns}} = 16\ t_q$$
>
> **Step 2. Compute round-trip propagation delay and allocate bit segments.**
> $$t_{\text{bus}} = \frac{L}{v_p} = \frac{60\text{ m}}{2.0 \times 10^8\text{ m/s}} = 300\text{ ns}$$
> $$t_{\text{prop,min}} = 2(t_{\text{bus}} + t_{\text{txrx}}) = 2(300\text{ ns} + 150\text{ ns}) = 900\text{ ns}$$
> $$\text{Prop\_Seg} = \left\lceil \frac{900\text{ ns}}{125\text{ ns}} \right\rceil = \lceil 7.2 \rceil = 8\ t_q$$
> With $\text{Sync\_Seg} = 1\ t_q$ and $\text{Prop\_Seg} = 8\ t_q$, $16 - 1 - 8 = 7\ t_q$ remain for phase segments. Choosing $\text{Phase\_Seg1} = 5\ t_q$ and $\text{Phase\_Seg2} = 2\ t_q$ gives $\text{SJW} = \min(4, 2) = 2\ t_q$ and sample point:
> $$\text{SP} = \frac{1 + 8 + 5}{16} \times 100\% = \frac{14}{16} \times 100\% = 87.5\%$$
>
> **Step 3. Compute maximum allowable oscillator tolerance.**
> $$\left(\frac{\Delta f}{f}\right)_1 = \frac{\text{SJW}}{20\,\text{NBT}} = \frac{2}{20(16)} = 0.006250 = 0.6250\%\;(6250\text{ ppm})$$
> $$\left(\frac{\Delta f}{f}\right)_2 = \frac{\min(\text{Phase\_Seg1},\,\text{Phase\_Seg2})}{2(13\,\text{NBT} - \text{Phase\_Seg2})} = \frac{\min(5, 2)}{2\big(13(16) - 2\big)} = \frac{2}{412} = 0.004854 = 0.4854\%\;(4854\text{ ppm})$$
> $$\left(\frac{\Delta f}{f}\right)_{\max} = \min(0.6250\%,\; 0.4854\%) = 0.4854\%\;(4854\text{ ppm})$$
>
> **Step 4. Compute maximum supported cable length for $\text{Prop\_Seg} = 8\ t_q = 1000\text{ ns}$.**
> $$2\left(\frac{L_{\max}}{v_p} + t_{\text{txrx}}\right) = 1000\text{ ns} \implies L_{\max} = \left(\frac{1000\text{ ns}}{2} - 150\text{ ns}\right)(2.0 \times 10^8\text{ m/s}) = (350 \times 10^{-9}\text{ s})(2.0 \times 10^8\text{ m/s}) = 70.0\text{ m}$$
>
> > [!success] Answer
> > (a) $T_{\text{bit}} = 2000\text{ ns}$, $t_q = 125\text{ ns}$, $\text{NBT} = 16\ t_q$; (b) $\text{Sync\_Seg} = 1$, $\text{Prop\_Seg} = 8$, $\text{Phase\_Seg1} = 5$, $\text{Phase\_Seg2} = 2$, $\text{SJW} = 2\ t_q$ ($\text{SP} = 87.5\%$); (c) $\Delta f / f \le 0.4854\%$ ($4854\text{ ppm}$); (d) $L_{\max} = 70.0\text{ m}$.

## 2. CAN 2.0A/2.0B framing, non-destructive arbitration, bit stuffing, and CAN FD

When an anti-lock brake controller and a cabin climate module both try to report on the same two wires at the exact same microsecond, classical Ethernet (CSMA/CD) would detect a collision, corrupt both frames, and force both nodes to wait random backoff times. A brake actuator cannot wait for a random backoff. CAN solves multi-master bus contention deterministically through **CSMA/CR with AMP (Carrier Sense Multiple Access with Collision Resolution and Arbitration on Message Priority)** *(ISO 11898-1)*.

### 2.1 Non-destructive bitwise arbitration

Every CAN frame begins with a single dominant Start-of-Frame (SOF) bit followed immediately by its **Identifier (ID)** transmitted Most Significant Bit (MSB) first: $11\text{ bits}$ in **CAN 2.0A (Base Frame)** or $29\text{ bits}$ in **CAN 2.0B (Extended Frame)**. As each node drives its ID bits onto the bus, it simultaneously reads the bus voltage back through its receiver.

If Node A (ID `0x10A` = `001 0000 1010`) and Node B (ID `0x114` = `001 0001 0100`) start at the same instant, their first six ID bits match. On the seventh bit, Node A drives a dominant `0` while Node B releases the bus to a recessive `1`. Because the physical wired-AND bus goes dominant (`0`), Node B reads `0` when it sent `1`, recognizes that a higher-priority message is on the wire, and immediately switches to listening mode. Node A continues transmitting without a single corrupted bit or wasted microsecond. **Lower numerical CAN IDs strictly hold higher bus priority** (`0x000` is highest) *(ISO 11898-1)*.

### 2.2 Frame overhead, NRZ bit stuffing, and worst-case transmission time

CAN uses Non-Return-to-Zero (NRZ) encoding, meaning long runs of identical `0`s or `1`s contain no voltage transitions for clock resynchronization. To guarantee frequent edges, the transmitter automatically inserts one complementary **stuff bit** after every $5$ consecutive identical bits from the Start-of-Frame through the end of the 15-bit CRC sequence; receivers strip these stuff bits transparently.

In the worst case, a bit pattern starts with $5$ identical bits, triggering a stuff bit, which then starts a run of $4$ more bits of the opposite polarity (creating $5$ identical bits including the stuff bit itself!) and triggers another stuff bit every $4$ raw bits. For a standard 11-bit CAN 2.0A data frame carrying $s_m \in [0, 8]$ data bytes, the unstuffed frame has $47 + 8s_m$ bits (including the 3-bit Inter-Frame Space, IFS), of which $34 + 8s_m$ bits lie inside the stuffed region. Adding the maximum possible stuff bits yields the exact worst-case frame transmission time *(Davis et al. 2007)*:

$$C_m = \left(47 + 8s_m + \left\lfloor \frac{34 + 8s_m - 1}{4} \right\rfloor\right)\tau_{\text{bit}} = (55 + 10s_m)\,\tau_{\text{bit}}$$

For a full $8$-byte CAN 2.0A frame ($s_m = 8$), the worst-case length is $55 + 80 = 135\text{ bits}$ ($24$ stuff bits added to $111$ raw bits). For an extended 29-bit CAN 2.0B frame, the unstuffed total is $67 + 8s_m$ bits ($54 + 8s_m$ stuffed), giving $C_m = \big(67 + 8s_m + \lfloor \frac{54 + 8s_m - 1}{4} \rfloor\big)\tau_{\text{bit}} = (80 + 10s_m)\,\tau_{\text{bit}}$, or $160\text{ bits}$ for $8$ data bytes *(Davis et al. 2007)*.

### 2.3 Error detection, fault confinement, CAN FD, and higher-layer protocols

CAN embeds five hardware error checks into every frame: **bit monitoring** (transmitter reads back every bit outside arbitration/ACK), **bit-stuffing rule check** (6 identical consecutive bits is an error), **15-bit CRC**, **form check** (fixed recessive delimiters), and **ACK slot check** (at least one healthy receiver must drive the ACK bit dominant). To stop a broken node from jamming the bus with endless error frames, every CAN controller maintains a **Transmit Error Counter (TEC)** and **Receive Error Counter (REC)** *(ISO 11898-1)*:
- **Error Active ($\text{TEC} \le 127$ and $\text{REC} \le 127$):** Normal operation; transmits active (dominant) error flags.
- **Error Passive ($128 \le \text{TEC} \le 255$ or $\text{REC} \ge 128$):** Transmits passive (recessive) error flags that do not interrupt other nodes.
- **Bus Off ($\text{TEC} > 255$):** Hardware disconnects the node from the bus completely until reset or recovery (128 occurrences of 11 consecutive recessive bits).

**CAN FD (Flexible Data-Rate, ISO 11898-1:2015)** lifts two classical CAN bottlenecks while keeping full physical-layer compatibility: once arbitration finishes and only one transmitter owns the bus, setting the **Bit Rate Switch (BRS)** bit accelerates the data and CRC phases up to **$5\text{--}8\text{ Mbps}$** and expands the payload from $8\text{ bytes}$ to **$64\text{ bytes}$** (protected by 17-bit or 21-bit CRCs with fixed stuff bits) *(ISO 11898-1:2015)*.

Because ISO 11898 defines only OSI Layers 1 and 2, industrial machines run higher-layer protocols on top of CAN: **CANopen (CiA 301)** for factory automation and servo drives (using real-time **PDOs** for cyclic process data, **SDOs** for configuration, **SYNC** frames, and **NMT** state control, up to 127 nodes) and **SAE J1939** (29-bit extended IDs) for heavy diesel engines and off-highway machinery.

### 2.4 Non-preemptive CAN response-time analysis (RTA)

Because a CAN frame already on the wire cannot be preempted mid-transmission, a high-priority message $m$ arriving just after a lower-priority frame started must wait for that single frame to finish. This introduces a non-preemptive **blocking delay** $B_m = \max_{k \in lp(m)} C_k$ (zero if no lower-priority messages exist). Once the bus frees up, message $m$ can still be delayed by higher-priority messages $j \in hp(m)$ winning arbitration ahead of it. In the revised CAN schedulability formulation *(Davis et al. 2007)*, the worst-case queueing delay $w_m$ before message $m$ wins arbitration is found by fixed-point iteration starting from $w_m^{(0)} = B_m$:

$$w_m^{(n+1)} = B_m + \sum_{j \in hp(m)} \left\lceil \frac{w_m^{(n)} + \tau_{\text{bit}}}{T_j} \right\rceil C_j, \qquad R_m = w_m + C_m$$

The $+\tau_{\text{bit}}$ term accounts for the fact that a higher-priority frame released just before the first bit of $m$ enters arbitration still beats $m$. The message meets its deadline whenever $R_m \le D_m$ (assuming $R_m \le T_m$, single-instance busy period) *(Davis et al. 2007)*.

![[can-rtos-02-can-arbitration-frame.webp|480]]
*Top: Non-destructive bitwise arbitration between Node A (0x10A) and Node B (0x114), where dominant logic 0 overrides recessive logic 1 at bit ID4. Bottom: Classical CAN 2.0A vs. CAN FD frame field structure. Drawn from ISO 11898-1:2015.*

> [!tip] Quick fact
> In CAN arbitration, **the lowest binary ID wins** because dominant is logic `0` and recessive is logic `1`. Also remember the $+ \tau_{\text{bit}}$ term in CAN queueing analysis: unlike preemptive CPU tasks, a CAN frame becomes uninterruptible only after it wins arbitration and begins transmitting *(Davis et al. 2007)*.

> [!example] Worked Example 2. Worst-Case CAN Frame Length, Bus Load, and Message Response-Time Analysis
> A mechatronic mobile robot runs four periodic CAN 2.0A (11-bit ID) messages at $500\text{ kbps}$ ($\tau_{\text{bit}} = 2.0\ \mu\text{s}$), with zero release jitter and deadlines $D_m = T_m$:
> - $M_1$ (`0x100`, Brake Torque): $s_1 = 4\text{ B}$, $T_1 = 1.0\text{ ms}$
> - $M_2$ (`0x200`, Wheel Encoder): $s_2 = 8\text{ B}$, $T_2 = 2.0\text{ ms}$
> - $M_3$ (`0x300`, Motor Temp Status): $s_3 = 8\text{ B}$, $T_3 = 5.0\text{ ms}$
> - $M_4$ (`0x400`, Diagnostic Log): $s_4 = 8\text{ B}$, $T_4 = 10.0\text{ ms}$
>
> Determine: (a) the worst-case stuffed bit length and transmission time $C_m$ of each message; (b) the total worst-case CAN bus utilization $U_{\text{CAN}}$; and (c) the worst-case response time $R_3$ of message $M_3$ using Davis et al. (2007) RTA. *(Adapted from Davis et al. 2007)*
>
> **Basis.** Standard 11-bit CAN 2.0A frames ($C_m = (55 + 10s_m)\tau_{\text{bit}}$); zero error frames; non-preemptive single-bus arbitration.
>
> **Step 1. Compute worst-case stuffed bit counts and transmission times.**
> $$C_1 = (55 + 10 \times 4)(2.0\ \mu\text{s}) = (95\text{ bits})(2.0\ \mu\text{s/bit}) = 190.0\ \mu\text{s}$$
> $$C_2 = C_3 = C_4 = (55 + 10 \times 8)(2.0\ \mu\text{s}) = (135\text{ bits})(2.0\ \mu\text{s/bit}) = 270.0\ \mu\text{s}$$
>
> **Step 2. Compute total worst-case bus utilization.**
> $$U_{\text{CAN}} = \frac{190\ \mu\text{s}}{1000\ \mu\text{s}} + \frac{270\ \mu\text{s}}{2000\ \mu\text{s}} + \frac{270\ \mu\text{s}}{5000\ \mu\text{s}} + \frac{270\ \mu\text{s}}{10000\ \mu\text{s}} = 0.190 + 0.135 + 0.054 + 0.027 = 0.406 = 40.60\%$$
>
> **Step 3. Run fixed-point RTA for $M_3$ (`0x300`).**
> Lower-priority blocking comes from $M_4$: $B_3 = C_4 = 270.0\ \mu\text{s}$. Higher-priority messages are $M_1$ and $M_2$.
> Start at $w_3^{(0)} = 270.0\ \mu\text{s}$:
> $$w_3^{(1)} = 270.0 + \left\lceil \frac{270.0 + 2.0}{1000.0} \right\rceil (190.0) + \left\lceil \frac{270.0 + 2.0}{2000.0} \right\rceil (270.0) = 270.0 + 1(190.0) + 1(270.0) = 730.0\ \mu\text{s}$$
> $$w_3^{(2)} = 270.0 + \left\lceil \frac{730.0 + 2.0}{1000.0} \right\rceil (190.0) + \left\lceil \frac{730.0 + 2.0}{2000.0} \right\rceil (270.0) = 270.0 + 1(190.0) + 1(270.0) = 730.0\ \mu\text{s}$$
> Iteration converges at $w_3 = 730.0\ \mu\text{s}$. Adding $M_3$'s own transmission time gives:
> $$R_3 = w_3 + C_3 = 730.0\ \mu\text{s} + 270.0\ \mu\text{s} = 1000.0\ \mu\text{s} = 1.000\text{ ms} \le D_3 = 5.0\text{ ms}$$
>
> > [!success] Answer
> > (a) $C_1 = 190.0\ \mu\text{s}$ ($95\text{ bits}$), $C_2 = C_3 = C_4 = 270.0\ \mu\text{s}$ ($135\text{ bits}$); (b) $U_{\text{CAN}} = 40.60\%$; (c) $R_3 = 1.000\text{ ms}$ (schedulable with $4.0\text{ ms}$ margin).

## 3. Deterministic Industrial Ethernet: EtherCAT, PROFINET IRT, and TSN

Walk up to a high-speed packaging machine or a five-axis CNC machining center where 16 servo drives must update torque setpoints every $500\ \mu\text{s}$ ($2\text{ kHz}$), and CAN hits a hard bandwidth ceiling: at $1\text{ Mbps}$, 16 drives sending 32 bytes each would saturate the wire completely. Standard office Ethernet ($100\text{ Mbps}$ or $1\text{ Gbps}$ IEEE 802.3 with TCP/IP) has plenty of raw speed, yet it fails hard real-time motion control for two reasons: standard switches buffer entire frames (**store-and-forward queuing**) behind random office traffic, and TCP/IP software stacks introduce unpredictable millisecond jitter *(IEC 61158; Bolton Ch. 15)*.

Industrial Ethernet protocols remove that randomness by modifying either how nodes process frames or how switches schedule time slots.

### 3.1 EtherCAT: processing on the fly

**EtherCAT (Ethernet for Control Automation Technology, IEC 61158)** eliminates switch queuing completely by running a single standard $100\text{ Mbps}$ full-duplex Ethernet frame (EtherType `0x88A4`) through a logical ring of slave drives *(IEC 61158; ETG)*:

> [!info] EtherCAT On-the-Fly Frame Processing
> An **EtherCAT Master** (a standard industrial PC NIC) transmits one Ethernet frame containing process data for all drives. As the frame passes through each slave's hardware **EtherCAT Slave Controller (ESC) ASIC**, the chip reads its assigned output bytes (`RxPDO`) and writes its sensor feedback bytes (`TxPDO`) **while the bits are still flying through the port** with only $0.3\text{ to }1.0\ \mu\text{s}$ of forwarding delay per node. The last slave in a daisy chain automatically loops the frame back along the return wire pair to the master.
>
> *(IEC 61158)*

Because one Ethernet frame replaces 16 separate frames, EtherCAT avoids sending 16 separate Ethernet headers, FCS trailers, and inter-frame gaps. Effective payload efficiency rises above $90\%$. Every EtherCAT datagram ends with a 16-bit **Working Counter (WKC)** that each ESC increments in hardware when it successfully accesses its memory; the master checks one integer at the end of the cycle to confirm every single drive received its command. An EtherCAT segment supports up to $65{,}535$ nodes, $100\text{ m}$ between adjacent copper nodes, and cycle times down to $30\text{--}100\ \mu\text{s}$ *(IEC 61158)*.

For $N_{\text{slaves}}$ drives exchanging $B_{\text{slave}}$ total process bytes each inside a single EtherCAT frame at bit rate $R_{\text{eth}} = 100\text{ Mbps}$, the total wire transmission plus ring transit time is:

$$B_{\text{wire}} = 8_{\text{pre}} + 14_{\text{hdr}} + (2_{\text{ecat}} + 10_{\text{dgram}} + N_{\text{slaves}} B_{\text{slave}} + 2_{\text{wkc}}) + 4_{\text{fcs}} + 12_{\text{ifg}} = 52 + N_{\text{slaves}} B_{\text{slave}}$$

$$t_{\text{total}} = \frac{8\,B_{\text{wire}}}{R_{\text{eth}}} + N_{\text{slaves}}\,t_{\text{esc}} + 2\,L_{\text{cable}}\,\tau_{\text{prop}}$$

where $t_{\text{esc}}$ is the round-trip ESC forwarding delay per node and $\tau_{\text{prop}} \approx 5\text{ ns/m}$ is the Cat5e/Cat6 cable delay.

### 3.2 PROFINET RT, PROFINET IRT, and IEEE 802.1Qbv TSN

**PROFINET (IEC 61158 / IEC 61784-2)** takes a switched-Ethernet approach with two real-time tiers:
- **PROFINET RT (Real-Time):** Bypasses the TCP/IP stack and places cyclic PLC I/O directly inside Layer 2 Ethernet frames (EtherType `0x8892`) tagged with VLAN priority (IEEE 802.1Q). It runs on standard managed switches with $1\text{--}10\text{ ms}$ cycle times and $\approx 100\ \mu\text{s}$ jitter, ideal for factory conveyors and valve islands.
- **PROFINET IRT (Isochronous Real-Time):** Uses specialized ASIC switches with synchronized clocks (PTCP) to carve each cycle ($250\ \mu\text{s}\text{ to }4\text{ ms}$) into a strictly reserved **red isochronous channel** (jitter $< 1\ \mu\text{s}$ for synchronized servo motion) followed by an open channel for RT and standard TCP/IP traffic.

**Time-Sensitive Networking (TSN, IEEE 802.1Qbv)** generalizes this time-slicing mechanism into an open IEEE Ethernet standard. Each TSN switch port runs a synchronized **Time-Aware Shaper (TAS)** governed by a repeating Gate Control List (GCL). Right before the high-priority motion gate opens, a **guard band** closes the low-priority TCP/IP gate early (by the duration of one maximum-size Ethernet frame, $\approx 12.3\ \mu\text{s}$ at $1\text{ Gbps}$ or $123\ \mu\text{s}$ at $100\text{ Mbps}$, or shortened via **frame preemption**, IEEE 802.1Qbu) so no stray background packet can delay a scheduled control frame *(IEEE 802.1Qbv)*.

| Protocol | Standard | Mechanism for Determinism | Typical Cycle Time | Clock Jitter | Best Industrial Fit |
|---|---|---|---|---|---|
| **Modbus TCP** | RFC / IEC | Standard TCP/IP polling | $10\text{--}100\text{ ms}$ | $> 1\text{ ms}$ | SCADA, HMI, non-critical VFDs |
| **PROFINET RT** | IEC 61158 | Layer 2 bypass + VLAN priority | $1\text{--}10\text{ ms}$ | $\sim 100\ \mu\text{s}$ | General PLC remote I/O |
| **PROFINET IRT** | IEC 61158 | Hardware-scheduled time slices | $250\ \mu\text{s}\text{--}4\text{ ms}$ | $< 1\ \mu\text{s}$ | Siemens-ecosystem multi-axis drives |
| **EtherCAT** | IEC 61158 | On-the-fly ESC ring processing | $50\ \mu\text{s}\text{--}1\text{ ms}$ | $< 100\text{ ns}$ | High-axis-count CNC and robotics |
| **Ethernet TSN** | IEEE 802.1Qbv | Standardized switch gate schedules | $100\ \mu\text{s}\text{--}2\text{ ms}$ | $< 1\ \mu\text{s}$ | Converged IT/OT plant backbones |

![[can-rtos-03-ethercat-profinet-tsn.webp|480]]
*Left: EtherCAT on-the-fly frame processing across daisy-chained ESC servo drives forming a logical ring. Right: PROFINET IRT / IEEE 802.1Qbv Time-Aware Shaper cycle showing reserved isochronous slot, best-effort window, and guard band. Drawn from IEC 61158 and IEEE 802.1Qbv.*

> [!tip] Quick fact
> In EtherCAT, a broken cable in a linear daisy chain halts communication to downstream nodes, whereas connecting the last slave back to a second NIC port on the master creates **cable redundancy**: if any single cable breaks, the master feeds both ends simultaneously with zero dropped cycles *(IEC 61158)*.

> [!example] Worked Example 3. EtherCAT Multi-Axis Servo Cycle Time and Bus Utilization
> A 16-axis packaging machine connects $N_{\text{slaves}} = 16$ servo drives in a linear EtherCAT chain ($100\text{ Mbps}$ full-duplex) over $L_{\text{cable}} = 80\text{ m}$ of total Cat5e cable ($\tau_{\text{prop}} = 5\text{ ns/m}$). Each drive exchanges $16\text{ bytes}$ of command data (`RxPDO`) and $16\text{ bytes}$ of feedback data (`TxPDO`), totaling $B_{\text{slave}} = 32\text{ B}$ per drive inside a single EtherCAT datagram. Each slave ESC adds $t_{\text{esc}} = 0.80\ \mu\text{s}$ of round-trip port forwarding delay. Determine: (a) the total wire frame size $B_{\text{wire}}$ and payload efficiency; (b) the frame serialization time $t_{\text{frame}}$, ESC delay, cable delay, and total cycle transit time $t_{\text{total}}$; and (c) the bus utilization at a $2\text{ kHz}$ ($500\ \mu\text{s}$) motion cycle and the maximum theoretical update rate. *(Adapted from IEC 61158 / ETG)*
>
> **Basis.** Single standard EtherCAT frame with $52\text{ B}$ fixed Ethernet + EtherCAT + IFG wire overhead; $512\text{ B}$ process payload satisfies the $46\text{--}1500\text{ B}$ Ethernet payload bounds without padding.
>
> **Step 1. Compute total process payload, wire bytes, and efficiency.**
> $$B_{\text{data}} = N_{\text{slaves}}\,B_{\text{slave}} = 16 \times 32\text{ B} = 512\text{ B}$$
> $$B_{\text{wire}} = 52\text{ B} + 512\text{ B} = 564\text{ B}$$
> $$\eta_{\text{payload}} = \frac{512\text{ B}}{564\text{ B}} \times 100\% = 90.78\%$$
>
> **Step 2. Compute frame wire time, ESC delay, cable delay, and total transit time.**
> $$t_{\text{frame}} = \frac{564\text{ B} \times 8\text{ bits/B}}{100 \times 10^6\text{ bits/s}} = 45.12\ \mu\text{s}$$
> $$t_{\text{esc,total}} = 16 \times 0.80\ \mu\text{s} = 12.80\ \mu\text{s}$$
> $$t_{\text{cable,rt}} = 2(80\text{ m})(5\text{ ns/m}) = 800\text{ ns} = 0.80\ \mu\text{s}$$
> $$t_{\text{total}} = 45.12 + 12.80 + 0.80 = 58.72\ \mu\text{s}$$
>
> **Step 3. Evaluate bus utilization at $2\text{ kHz}$ ($T_{\text{cycle}} = 500\ \mu\text{s}$) and maximum theoretical rate.**
> $$U_{\text{EtherCAT}} = \frac{58.72\ \mu\text{s}}{500\ \mu\text{s}} \times 100\% = 11.74\%$$
> $$f_{\max} = \frac{1}{58.72 \times 10^{-6}\text{ s}} = 17.03\text{ kHz}$$
>
> > [!success] Answer
> > (a) $B_{\text{wire}} = 564\text{ B}$ ($90.78\%$ payload efficiency); (b) $t_{\text{frame}} = 45.12\ \mu\text{s}$, $t_{\text{esc,total}} = 12.80\ \mu\text{s}$, $t_{\text{cable,rt}} = 0.80\ \mu\text{s}$, $t_{\text{total}} = 58.72\ \mu\text{s}$; (c) $U = 11.74\%$ at $2\text{ kHz}$ ($f_{\max} = 17.03\text{ kHz}$).

## 4. Precision clock synchronization: IEEE 1588v2 PTP and EtherCAT Distributed Clocks

Suppose two linear servo axes on a laser cutter move together at $2.0\text{ m/s}$ to trace a $45^\circ$ diagonal cut. If Drive X executes its position update $50\ \mu\text{s}$ later than Drive Y because their internal quartz oscillators drifted apart, Drive X lags by $\Delta x = v\,\Delta t = (2.0\text{ m/s})(50\ \mu\text{s}) = 100\ \mu\text{m}$ ($0.1\text{ mm}$) and gouges the workpiece beyond tolerance. Even standard $\pm 25\text{ ppm}$ quartz crystals drift apart by up to $50\text{ ns}$ every millisecond ($50\ \mu\text{s}$ every second). High-speed multi-axis motion therefore requires hardware clock synchronization that holds every drive across the machine within **$100\text{ to }500\text{ ns}$** of a single master timebase *(IEEE 1588; IEC 61158)*.

### 4.1 Hardware timestamping and the IEEE 1588v2 PTP four-timestamp exchange

Network Time Protocol (NTP) achieves millisecond accuracy because software timestamps packets inside the operating system after interrupt and buffer delays. **IEEE 1588v2 Precision Time Protocol (PTP)** achieves sub-$100\text{ ns}$ accuracy by capturing timestamps directly inside the Ethernet PHY/MAC hardware the instant the frame's Start-of-Frame Delimiter crosses the wire *(IEEE 1588)*:

> [!info] IEEE 1588v2 PTP Offset and Path Delay
> In a two-way PTP sync exchange, the **Grandmaster** sends a `Sync` message at master time $t_1$ (delivered in the packet or a `Follow_Up` message), which the **Slave** timestamps on arrival at slave time $t_2$. The slave then sends a `Delay_Req` message at slave time $t_3$, which the master timestamps on arrival at master time $t_4$ and returns via `Delay_Resp`.
>
> Assuming symmetric forward and reverse propagation delays ($d_{ms} = d_{sm} = d$) and slave clock offset $\theta = t_{\text{slave}} - t_{\text{master}}$:
> $$t_2 - t_1 = d + \theta, \qquad t_4 - t_3 = d - \theta$$
>
> Adding and subtracting these two equations yields the exact mean path delay $d$ and clock offset $\theta$:
> $$d = \frac{(t_2 - t_1) + (t_4 - t_3)}{2}, \qquad \theta = \frac{(t_2 - t_1) - (t_4 - t_3)}{2}$$
>
> *(IEEE 1588)*

A critical subtlety governs industrial Ethernet switches: if forward and reverse physical delays differ ($d_{ms} \ne d_{sm}$, for example due to asymmetric fiber lengths or switch queuing), substituting $t_2 - t_1 = d_{ms} + \theta_{\text{true}}$ and $t_4 - t_3 = d_{sm} - \theta_{\text{true}}$ into the offset formula gives $\theta_{\text{calc}} = \theta_{\text{true}} + (d_{ms} - d_{sm})/2$. Any uncompensated link asymmetry $\Delta_{\text{asym}} = d_{ms} - d_{sm}$ injects a permanent clock error of exactly **half the asymmetry**:

$$\theta_{\text{err}} = \frac{d_{ms} - d_{sm}}{2}$$

To prevent switch queuing from injecting variable asymmetry, industrial PTP switches act as **Transparent Clocks (TC)** that measure each packet's exact residence time inside the switch and add it to a hardware correction field in the PTP header *(IEEE 1588)*.

### 4.2 EtherCAT Distributed Clocks (DC) and sync interval budgeting

**EtherCAT Distributed Clocks (DC)** use the first DC-capable slave in the ring as the reference clock. During startup, the master sends a single broadcast frame whose arrival time is latched by every slave's port hardware on both the forward and return paths, allowing the master to calculate each slave's exact cable propagation delay to nanosecond resolution. During operation, a short cyclic sync datagram updates each slave's internal PI phase-locked loop (PLL) to steer its local oscillator frequency so synchronization jitter stays below $100\text{ ns}$ *(IEC 61158)*.

Between synchronization updates spaced by $T_{\text{sync}}$, two crystals with worst-case relative frequency drift $\delta_{\text{rel}} = |\delta_{\text{master}}| + |\delta_{\text{slave}}|$ accumulate a maximum clock skew of $\Delta t_{\text{drift}} = \delta_{\text{rel}}\,T_{\text{sync}}$. Holding skew below a target jitter budget $\Delta t_{\max}$ therefore caps the sync interval at:

$$T_{\text{sync,max}} = \frac{\Delta t_{\max}}{\delta_{\text{rel}}}$$

![[can-rtos-04-ptp-clock-sync.webp|480]]
*Left: IEEE 1588v2 PTP four-timestamp Sync and Delay_Req exchange with hardware timestamps for Worked Example 4. Right: Sawtooth clock drift accumulation between 10 ms sync pulses under 20 ppm and 50 ppm relative crystal drift. Drawn from IEEE Std 1588-2019.*

> [!tip] Quick fact
> A positive PTP offset $\theta = t_{\text{slave}} - t_{\text{master}} > 0$ means the **slave clock is ahead** of the master and must slow down (subtract $\theta$); $\theta < 0$ means the slave clock lags behind. Always check the sign before applying a correction *(IEEE 1588)*.

> [!example] Worked Example 4. IEEE 1588v2 PTP Offset, Path Delay, Asymmetry Error, and Contouring Skew
> A CNC servo drive synchronizes with a Grandmaster PLC using IEEE 1588v2 PTP hardware timestamping. One measurement cycle records $t_1 = 1{,}000{,}000\text{ ns}$, $t_2 = 1{,}003{,}420\text{ ns}$, $t_3 = 2{,}500{,}000\text{ ns}$, and $t_4 = 2{,}497{,}780\text{ ns}$. Determine: (a) the mean path delay $d$ and slave clock offset $\theta$; (b) the residual synchronization error if the true forward delay is $d_{ms} = 680\text{ ns}$ and reverse delay is $d_{sm} = 520\text{ ns}$; and (c) the maximum sync interval $T_{\text{sync,max}}$ required to keep relative crystal drift ($\pm 25\text{ ppm}$ per node, $50\text{ ppm}$ worst-case relative) within a $500\text{ ns}$ budget, plus the resulting contouring error on a $2.0\text{ m/s}$ axis compared to an unsynchronized $50\ \mu\text{s}$ skew. *(Adapted from IEEE Std 1588-2019)*
>
> **Basis.** Hardware PHY timestamping; constant offset during the $1.5\text{ ms}$ exchange; worst-case opposite-sign oscillator drift.
>
> **Step 1. Compute timestamp differences, mean path delay, and clock offset.**
> $$t_2 - t_1 = 1{,}003{,}420\text{ ns} - 1{,}000{,}000\text{ ns} = +3420\text{ ns}$$
> $$t_4 - t_3 = 2{,}497{,}780\text{ ns} - 2{,}500{,}000\text{ ns} = -2220\text{ ns}$$
> $$d = \frac{3420 + (-2220)}{2} = \frac{1200}{2} = 600.0\text{ ns}$$
> $$\theta = \frac{3420 - (-2220)}{2} = \frac{5640}{2} = +2820.0\text{ ns}\;(\text{slave ahead of master})$$
>
> **Step 2. Compute uncompensated path-asymmetry error.**
> $$\theta_{\text{err}} = \frac{d_{ms} - d_{sm}}{2} = \frac{680\text{ ns} - 520\text{ ns}}{2} = 80.0\text{ ns}$$
>
> **Step 3. Compute maximum sync interval and axis contouring error.**
> $$T_{\text{sync,max}} = \frac{\Delta t_{\max}}{\delta_{\text{rel}}} = \frac{500 \times 10^{-9}\text{ s}}{50 \times 10^{-6}} = 0.010\text{ s} = 10.0\text{ ms}\;(100\text{ Hz sync rate})$$
> $$\Delta x_{\text{50}\,\mu\text{s}} = (2.0\text{ m/s})(50 \times 10^{-6}\text{ s}) = 100.0\ \mu\text{m}, \qquad \Delta x_{\text{500 ns}} = (2.0\text{ m/s})(500 \times 10^{-9}\text{ s}) = 1.0\ \mu\text{m}$$
>
> > [!success] Answer
> > (a) $d = 600.0\text{ ns}$, $\theta = +2820.0\text{ ns}$ (slave ahead); (b) $\theta_{\text{err}} = 80.0\text{ ns}$; (c) $T_{\text{sync,max}} = 10.0\text{ ms}$ ($100\text{ Hz}$); axis contouring error drops from $100.0\ \mu\text{m}$ to $1.0\ \mu\text{m}$.

## 5. Real-time operating system (RTOS) kernel mechanics and preemption

Section 4 of [[Digital logic, microcontrollers & PLCs]] introduced the choice between a bare-metal superloop and a Real-Time Operating System (RTOS). On a modern 32-bit mechatronics controller (such as an ARM Cortex-M4/M7 running FreeRTOS or Zephyr) that simultaneously executes a $1\text{ kHz}$ FOC motor loop, a CANopen stack, an EtherCAT slave interface, and safety diagnostics, understanding what the RTOS kernel physically does in SRAM and CPU registers separates deterministic firmware from sporadic stack-corruption crashes *(Barry Ch. 3, 6; Buttazzo Ch. 1)*.

### 5.1 Task Control Blocks (TCBs), stacks, and the four-state lifecycle

An RTOS creates the illusion of parallel execution on a single CPU core by assigning every task two private regions in SRAM *(Barry Ch. 3)*:
1. **Task Control Block (TCB, typically $64\text{--}128\text{ B}$):** A kernel struct storing the task's current top-of-stack pointer (`pxTopOfStack`), priority level, state-list pointers, and task name.
2. **Private Stack (typically $512\text{ B}$ to $4\text{ KiB}$ per task):** Holds local variables, function return addresses, and saved CPU registers whenever the task is preempted.

Because microcontrollers rarely include virtual memory swap space, a **stack overflow** overwrites without raising a hardware fault the neighboring task's TCB or global PID gains. Safety-critical firmware guards against overflow using static stack-depth analysis, **high-water-mark checking** (filling stacks with `0xA5` at boot and measuring unused bytes), and hardware **Memory Protection Unit (MPU)** guard regions that trigger an immediate fault exception if a stack pointer crosses its boundary.

Every task sits in exactly one of four states *(Barry Ch. 3)*:
- **Running:** Currently executing on the CPU core.
- **Ready:** Eligible to run, waiting in the priority ready list because a higher-priority task owns the CPU.
- **Blocked:** Sleeping until a time delay expires (`vTaskDelayUntil`) or an external event arrives (mutex, queue, semaphore, or ISR notification). Blocked tasks consume **zero CPU cycles**.
- **Suspended:** Explicitly paused by firmware (`vTaskSuspend`) until resumed; ignores timeouts and events.

### 5.2 Hardware context switching (`SysTick` and `PendSV`) and ISR deferral

On ARM Cortex-M processors, the RTOS uses two dedicated system exceptions to switch tasks cleanly without disrupting fast hardware interrupts *(Barry Ch. 6)*:
- **`SysTick` timer interrupt:** Fires at a fixed tick period $T_{\text{tick}}$ (typically $1\text{ ms}$, $f_{\text{tick}} = 1\text{ kHz}$) to advance software timers and wake sleeping tasks. Setting $f_{\text{tick}}$ too high wastes CPU bandwidth in kernel overhead:
  $$U_{\text{tick}} = \frac{C_{\text{tick}}}{T_{\text{tick}}} = C_{\text{tick}}\,f_{\text{tick}}$$
- **`PendSV` (Pendable Service Call):** Configured at the **lowest interrupt priority** in the NVIC. Whenever `SysTick` or a peripheral ISR (such as an encoder capture or CAN Rx interrupt) wakes a higher-priority task, it simply pends `PendSV` and returns immediately. Once all higher-priority hardware ISRs finish, `PendSV` executes: the Cortex-M hardware has already stacked 8 caller-saved registers (`R0–R3, R12, LR, PC, xPSR` in 12 clock cycles), so `PendSV` saves the remaining 8 callee-saved registers (`R4–R11`, plus `S16–S31` if FPU is active) onto the outgoing task's stack, swaps the stack pointer via the incoming task's TCB, restores the incoming registers, and exits straight into the new task.

To keep interrupts fast and deterministic, industrial RTOS firmware follows **deferred interrupt processing**: the hardware ISR reads the peripheral register, clears the interrupt flag, posts a lightweight **direct-to-task notification** or queue item (`FromISR` API), and returns in a few microseconds. The heavy math runs inside the awakened high-priority task.

### 5.3 Worst-case interrupt-to-task dispatch latency

When a physical encoder index pulse or emergency limit switch triggers an external interrupt pin, the worst-case time until the first instruction of the awakened high-priority control task executes is the sum of four deterministic terms:

$$t_{\text{dispatch,max}} = t_{\text{crit,max}} + t_{\text{hw\_stack}} + t_{\text{ISR}} + t_{\text{ctx}}$$

where $t_{\text{crit,max}}$ is the longest interval any lower-priority task or kernel routine disables interrupts (masked critical section), $t_{\text{hw\_stack}}$ is hardware exception entry stacking ($12\text{ cycles}/f_{\text{CPU}}$ on Cortex-M4), $t_{\text{ISR}}$ is the ISR execution time, and $t_{\text{ctx}}$ is the `PendSV` context-switch time *(Barry Ch. 6; Liu Ch. 1)*.

![[can-rtos-05-rtos-kernel-context-switch.webp|480]]
*Left: Four-state preemptive RTOS task lifecycle (Running, Ready, Blocked, Suspended). Right: ARM Cortex-M interrupt-to-task dispatch timeline illustrating critical-section masking, hardware stacking, ISR execution, and PendSV context switch for Worked Example 5. Drawn from Barry Ch. 3 and Ch. 6.*

> [!tip] Quick fact
> Never use blocking calls (such as `xSemaphoreTake` with a non-zero timeout or `printf`) inside an ISR, and never poll a flag in a `while` loop inside a high-priority RTOS task. A spinning high-priority task never enters the **Blocked** state and starves every lower-priority task on the processor permanently *(Barry Ch. 3)*.

> [!example] Worked Example 5. RTOS SRAM Budget, SysTick Overhead, and Worst-Case Dispatch Latency
> An ARM Cortex-M4 microcontroller running FreeRTOS at $f_{\text{CPU}} = 168\text{ MHz}$ runs four tasks: Motion Control ($2048\text{ B}$ stack), CAN Stack ($1536\text{ B}$), Telemetry ($1024\text{ B}$), and Idle ($512\text{ B}$). Each TCB requires $96\text{ B}$ of SRAM, and one inter-task sensor queue holds $16$ messages of $16\text{ B}$ each. The `SysTick` handler consumes $420\text{ clock cycles}$ per tick. Determine: (a) total RTOS SRAM consumption for stacks, TCBs, and the queue; (b) `SysTick` CPU overhead at $f_{\text{tick}} = 1\text{ kHz}$ vs. $10\text{ kHz}$; and (c) worst-case interrupt-to-task dispatch latency if the longest masked critical section is $t_{\text{crit,max}} = 3.0\ \mu\text{s}$, hardware stacking takes $12\text{ cycles}$, the encoder ISR runs in $t_{\text{ISR}} = 1.8\ \mu\text{s}$, and `PendSV` context switching takes $168\text{ cycles}$ ($1.0\ \mu\text{s}$). *(Adapted from Barry Ch. 3 and Ch. 6)*
>
> **Basis.** Static SRAM allocation without dynamic fragmentation; zero FPU lazy-stacking overhead in this ISR; single-core Cortex-M4 execution at $168\text{ MHz}$.
>
> **Step 1. Compute total RTOS SRAM footprint.**
> $$\text{SRAM}_{\text{stacks}} = 2048 + 1536 + 1024 + 512 = 5120\text{ B}$$
> $$\text{SRAM}_{\text{TCBs}} = 4 \times 96\text{ B} = 384\text{ B}, \qquad \text{SRAM}_{\text{queue}} = 16 \times 16\text{ B} = 256\text{ B}$$
> $$\text{SRAM}_{\text{total}} = 5120 + 384 + 256 = 5760\text{ B} = 5.625\text{ KiB}$$
>
> **Step 2. Compute `SysTick` execution time and CPU utilization at $1\text{ kHz}$ and $10\text{ kHz}$.**
> $$C_{\text{tick}} = \frac{420\text{ cycles}}{168 \times 10^6\text{ cycles/s}} = 2.50\ \mu\text{s}$$
> $$U_{\text{tick}}(1\text{ kHz}) = (2.50 \times 10^{-6}\text{ s})(1000\text{ Hz}) = 0.0025 = 0.25\%$$
> $$U_{\text{tick}}(10\text{ kHz}) = (2.50 \times 10^{-6}\text{ s})(10{,}000\text{ Hz}) = 0.0250 = 2.50\%$$
>
> **Step 3. Compute hardware stacking delay and total worst-case dispatch latency.**
> $$t_{\text{hw\_stack}} = \frac{12\text{ cycles}}{168 \times 10^6\text{ cycles/s}} = 0.0714\ \mu\text{s}$$
> $$t_{\text{dispatch,max}} = 3.000 + 0.0714 + 1.800 + 1.000 = 5.871\ \mu\text{s}$$
>
> > [!success] Answer
> > (a) $\text{SRAM}_{\text{total}} = 5760\text{ B}$ ($5.625\text{ KiB}$); (b) $U_{\text{tick}} = 0.25\%$ at $1\text{ kHz}$ and $2.50\%$ at $10\text{ kHz}$; (c) $t_{\text{dispatch,max}} = 5.871\ \mu\text{s}$.

## 6. Formal real-time scheduling: RMA, EDF, and exact Response-Time Analysis (RTA)

[[Mechatronic architecture & interfacing]] established the **Liu-Layland Rate-Monotonic Analysis (RMA)** utilization bound for $n$ independent periodic tasks with deadlines equal to periods ($D_i = T_i$) and priorities assigned inversely to period (shortest period gets highest priority):

$$U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le U_{\text{LL}}(n) = n\left(2^{1/n} - 1\right) \xrightarrow{n \to \infty} \ln 2 \approx 0.6931$$

In real industrial firmware, total CPU utilization often reaches $80\%$ to $90\%$. Failing the Liu-Layland test ($U > U_{\text{LL}}(n)$) does **not** prove the system will miss deadlines; it only means the quick sufficient test is inconclusive. Proving whether a heavily loaded controller meets every deadline requires **exact Response-Time Analysis (RTA)** *(Buttazzo Ch. 4; Liu Ch. 6)*.

### 6.1 Critical instant theorem and exact Response-Time Analysis (RTA)

Liu and Layland proved that the worst-case response time of any fixed-priority periodic task $\tau_i$ occurs at the **critical instant**: the moment when $\tau_i$ is released simultaneously with every higher-priority task $j \in hp(i)$. During an interval of length $R_i$ starting at $t = 0$, each higher-priority task $\tau_j$ can preempt $\tau_i$ at most $\lceil R_i / T_j \rceil$ times and consume $\lceil R_i / T_j \rceil C_j$ of CPU time *(Buttazzo Ch. 4)*.

> [!info] Exact Response-Time Analysis (RTA)
> For a fixed-priority task $\tau_i$ with worst-case execution time $C_i$, period $T_i$, relative deadline $D_i \le T_i$, and worst-case blocking time $B_i$, the exact worst-case response time $R_i$ is the smallest fixed point of:
> $$R_i^{(k+1)} = C_i + B_i + \sum_{j \in hp(i)} \left\lceil \frac{R_i^{(k)}}{T_j} \right\rceil C_j$$
> initialized at $R_i^{(0)} = C_i + B_i$. The iteration stops as soon as $R_i^{(k+1)} = R_i^{(k)}$ (schedulable if $R_i \le D_i$) or $R_i^{(k+1)} > D_i$ (unschedulable, deadline missed).
>
> *(Buttazzo Ch. 4; Audsley et al. 1993)*

Exact RTA is **both necessary and sufficient** (for $D_i \le T_i$): a task set passes RTA if and only if every task meets every deadline from the critical instant. Notice also that when task periods are **harmonic** (every longer period is an integer multiple of shorter periods, such as $1\text{ ms}$, $2\text{ ms}$, and $10\text{ ms}$), RMA achieves $100\%$ schedulable CPU utilization!

### 6.2 Deadline-Monotonic (DM) vs. Earliest Deadline First (EDF)

When a task's deadline is tighter than its period ($D_i < T_i$, such as a safety fault task checked every $10\text{ ms}$ that must respond within $2\text{ ms}$), assigning priorities by period is no longer optimal. **Deadline-Monotonic (DM)** scheduling assigns higher fixed priority to the task with the shorter relative deadline $D_i$ and is proved optimal among all fixed-priority policies *(Buttazzo Ch. 4)*.

In contrast, **Earliest Deadline First (EDF)** is a **dynamic-priority** scheduler: at every scheduling point, the CPU runs whichever ready job has the closest absolute deadline. For independent preemptive tasks with $D_i = T_i$, EDF is optimal on a single processor with an exact necessary and sufficient bound of **$U = \sum (C_i / T_i) \le 1.0$ ($100\%$)** *(Buttazzo Ch. 2, 4)*.

Why, then, do FreeRTOS, Zephyr, and AUTOSAR automotive controllers almost universally default to fixed-priority RMA/DM instead of EDF? Under a transient **CPU overload** ($U > 1.0$ due to an unexpected sensor storm or error burst), EDF exhibits the **domino effect**: one missed deadline pushes the next closest deadline late so every task in the system can miss its deadline unpredictably. Under fixed-priority RMA/DM, overload degrades gracefully: the highest-priority motor current and safety tasks keep meeting every deadline while only the lowest-priority logging or UI tasks miss theirs *(Buttazzo Ch. 4)*.

![[can-rtos-06-rma-rta-edf-schedule.webp|480]]
*Left: Preemptive RMA Gantt chart from the critical instant t = 0 for Worked Example 6, proving tau_3 completes at R_3 = 8.0 ms <= D_3 = 10.0 ms despite U = 85.0%. Right: Liu-Layland RMA sufficiency curve vs. 100% EDF exact bound. Drawn from Buttazzo Ch. 4.*

> [!tip] Quick fact
> **Never stop after failing the Liu-Layland test** ($U > n(2^{1/n}-1)$). Liu-Layland is a fast sufficient screening test only. Always run exact RTA before concluding a fixed-priority task set is unschedulable or adding faster hardware *(Buttazzo Ch. 4)*.

> [!example] Worked Example 6. Exact Response-Time Analysis (RTA) vs. Liu-Layland Bound
> An embedded servo controller runs three independent periodic tasks ($D_i = T_i$, $B_i = 0$) under preemptive Rate-Monotonic priority assignment:
> - $\tau_1$ (Current Loop, highest priority): $C_1 = 1.0\text{ ms}$, $T_1 = 4.0\text{ ms}$
> - $\tau_2$ (CAN Tx/Rx, medium priority): $C_2 = 1.5\text{ ms}$, $T_2 = 5.0\text{ ms}$
> - $\tau_3$ (Trajectory Planner, lowest priority): $C_3 = 3.0\text{ ms}$, $T_3 = 10.0\text{ ms}$
>
> Determine: (a) total CPU utilization $U$ and the 3-task Liu-Layland bound $U_{\text{LL}}(3)$; (b) whether the task set is schedulable under EDF; and (c) the exact worst-case response times $R_1$, $R_2$, and $R_3$ under RMA using RTA. *(Adapted from Buttazzo Ch. 4)*
>
> **Basis.** Preemptive uniprocessor scheduling; zero context-switch and blocking overhead; critical instant release at $t = 0$.
>
> **Step 1. Compute total CPU utilization and Liu-Layland bound.**
> $$U = \frac{1.0}{4.0} + \frac{1.5}{5.0} + \frac{3.0}{10.0} = 0.250 + 0.300 + 0.300 = 0.850\;(85.0\%)$$
> $$U_{\text{LL}}(3) = 3\left(2^{1/3} - 1\right) = 3(1.25992 - 1) = 0.7798\;(77.98\%)$$
> Because $U = 85.0\% > 77.98\%$, the Liu-Layland test is inconclusive under RMA. Under EDF, $U = 0.850 \le 1.0$, so the set is immediately guaranteed schedulable.
>
> **Step 2. Compute exact RTA for $\tau_1$ and $\tau_2$.**
> For $\tau_1$ (no higher-priority tasks):
> $$R_1 = C_1 = 1.00\text{ ms} \le D_1 = 4.0\text{ ms}\;(\text{OK})$$
> For $\tau_2$, start at $R_2^{(0)} = 1.50\text{ ms}$:
> $$R_2^{(1)} = 1.50 + \left\lceil \frac{1.50}{4.0} \right\rceil (1.00) = 1.50 + 1(1.00) = 2.50\text{ ms}$$
> $$R_2^{(2)} = 1.50 + \left\lceil \frac{2.50}{4.0} \right\rceil (1.00) = 1.50 + 1(1.00) = 2.50\text{ ms} \le D_2 = 5.0\text{ ms}\;(\text{OK})$$
>
> **Step 3. Compute exact RTA for $\tau_3$.**
> Start at $R_3^{(0)} = 3.00\text{ ms}$:
> $$R_3^{(1)} = 3.00 + \left\lceil \frac{3.00}{4.0} \right\rceil (1.00) + \left\lceil \frac{3.00}{5.0} \right\rceil (1.50) = 3.00 + 1(1.00) + 1(1.50) = 5.50\text{ ms}$$
> $$R_3^{(2)} = 3.00 + \left\lceil \frac{5.50}{4.0} \right\rceil (1.00) + \left\lceil \frac{5.50}{5.0} \right\rceil (1.50) = 3.00 + 2(1.00) + 2(1.50) = 8.00\text{ ms}$$
> $$R_3^{(3)} = 3.00 + \left\lceil \frac{8.00}{4.0} \right\rceil (1.00) + \left\lceil \frac{8.00}{5.0} \right\rceil (1.50) = 3.00 + 2(1.00) + 2(1.50) = 8.00\text{ ms} \le D_3 = 10.0\text{ ms}\;(\text{OK})$$
>
> > [!success] Answer
> > (a) $U = 85.0\% > U_{\text{LL}}(3) = 77.98\%$ (Liu-Layland inconclusive); (b) Schedulable under EDF ($U \le 100\%$); (c) Exact RMA response times: $R_1 = 1.00\text{ ms}$, $R_2 = 2.50\text{ ms}$, $R_3 = 8.00\text{ ms}$ (all tasks schedulable under RMA).

## 7. Shared-resource synchronization: Priority Inheritance, Priority Ceiling, and Lock-Free Design

Real embedded tasks are never completely independent: a high-priority control task and a low-priority diagnostic task often share the same SPI encoder bus or CAN transmit mailbox protected by a mutual-exclusion lock (**mutex**). Section 4.1 of [[Digital logic, microcontrollers & PLCs]] introduced **priority inversion**, the exact fault that caused repeated watchdog resets on NASA's Mars Pathfinder rover in 1997 when a medium-priority communications task preempted a low-priority meteorological task holding a shared bus mutex needed by the high-priority bus-management task *(Buttazzo Ch. 7)*.

### 7.1 Priority Inheritance Protocol (PIP) vs. Immediate Priority Ceiling Protocol (IPCP)

**Priority Inheritance Protocol (PIP)** temporarily elevates the priority of a low-priority task holding a mutex to match the highest-priority task currently blocked on that mutex. PIP eliminates unbounded interference from unrelated medium-priority tasks, yet it leaves two subtle hazards unsolved *(Buttazzo Ch. 7; Liu Ch. 8)*:
1. **Chained blocking:** If high-priority task $\tau_1$ needs $K$ distinct mutexes currently held by $K$ lower-priority tasks, $\tau_1$ can be blocked up to $K$ separate times in a single job.
2. **Deadlock:** If $\tau_3$ locks mutex $M_A$ and gets preempted by $\tau_1$, which locks $M_B$ and requests $M_A$, $\tau_1$ blocks and $\tau_3$ inherits $P_1$, then requests $M_B$ and blocks forever.

Industrial real-time standards (including **OSEK/AUTOSAR** in automotive ECUs and Ada Ravenscar) eliminate both hazards using the **Immediate Priority Ceiling Protocol (IPCP)**, also called the **Highest Locker Protocol (HLP)** *(Buttazzo Ch. 7)*:

> [!info] Immediate Priority Ceiling Protocol (IPCP)
> Every shared mutex $M_k$ is assigned a static **priority ceiling** equal to the highest priority of any task that ever locks it:
> $$C(M_k) = \max\left\{P_j \;\big|\; \tau_j \text{ uses } M_k\right\}$$
>
> The instant any task locks $M_k$, its active priority immediately rises to $C(M_k)$ until it releases $M_k$. Because no other task that uses $M_k$ (or any lower-ceiling mutex) can preempt the holder while it sits at $C(M_k)$, IPCP mathematically guarantees:
> 1. **Single-blocking bound:** Any task $\tau_i$ can be blocked by at most **one** critical section of a lower-priority task whose ceiling satisfies $C(M_k) \ge P_i$:
>    $$B_i = \max\left\{c_{j,k} \;\big|\; P_j < P_i \text{ and } C(M_k) \ge P_i\right\}$$
> 2. **Complete deadlock freedom:** Circular wait is impossible on a uniprocessor without requiring strict lock-ordering discipline across tasks.
>
> *(Buttazzo Ch. 7; Sha, Rajkumar, & Lehoczky 1990)*

With exact blocking terms $B_i$ known, each task $\tau_i$ is verified either via the modified Liu-Layland sufficient test:

$$\sum_{j=1}^{i} \frac{C_j}{T_j} + \frac{B_i}{T_i} \le i\left(2^{1/i} - 1\right)$$

or by substituting $B_i$ directly into the exact RTA recurrence from Section 6.1 *(Buttazzo Ch. 7)*.

### 7.2 Lock-free SPSC ring buffers and double buffering

Even a bounded $0.4\text{ ms}$ mutex block is unacceptable inside a $20\text{ kHz}$ ($50\ \mu\text{s}$) motor current ISR. High-frequency control loops therefore avoid mutexes entirely using **lock-free data structures**:
- **Single-Producer Single-Consumer (SPSC) Ring Buffer:** An ISR writes new CAN frames or ADC samples while advancing only a `head` index; a consumer task reads frames while advancing only a `tail` index. With atomic single-word index writes (and memory barriers on out-of-order cores), neither side ever locks a mutex or disables interrupts.
- **Double Buffering (Ping-Pong Buffers):** A DMA controller fills Buffer A with ADC samples while the PID task processes Buffer B, swapping pointers atomically at the end of each frame with zero blocking *(Barry Ch. 6)*.

![[can-rtos-07-pip-pcp-blocking.webp|480]]
*Top: Unbounded priority inversion when medium-priority tau_2 preempts mutex holder tau_3 while high-priority tau_1 waits. Bottom: Immediate Priority Ceiling Protocol (IPCP) boosting tau_3 to ceiling P_1 immediately upon acquiring M_CAN, bounding B_1 <= 0.4 ms and preventing deadlock for Worked Example 7. Drawn from Buttazzo Ch. 7.*

> [!tip] Quick fact
> Under IPCP, a task $\tau_i$ can be blocked even by a mutex it **never uses itself**, as long as a lower-priority task holds a mutex whose ceiling is $\ge P_i$ (ceiling blocking). That single bounded block is the exact price that purchases complete deadlock freedom *(Buttazzo Ch. 7)*.

> [!example] Worked Example 7. IPCP Mutex Ceilings, Blocking-Time Analysis ($B_i$), and Schedulability
> Three periodic tasks on a single-core RTOS ($D_i = T_i$, fixed RMA priorities $P_1 > P_2 > P_3$) share two mutexes: $M_{\text{CAN}}$ (CAN transmit mailbox) and $M_{\text{SPI}}$ (SPI encoder bus), managed under the Immediate Priority Ceiling Protocol (IPCP):
> - $\tau_1$ ($P_1 = 3$, highest): $C_1 = 0.8\text{ ms}$, $T_1 = 4.0\text{ ms}$; locks $M_{\text{CAN}}$ for $0.2\text{ ms}$.
> - $\tau_2$ ($P_2 = 2$, medium): $C_2 = 1.2\text{ ms}$, $T_2 = 6.0\text{ ms}$; locks $M_{\text{SPI}}$ for $0.3\text{ ms}$.
> - $\tau_3$ ($P_3 = 1$, lowest): $C_3 = 2.0\text{ ms}$, $T_3 = 12.0\text{ ms}$; locks $M_{\text{CAN}}$ for $0.4\text{ ms}$ and separately locks $M_{\text{SPI}}$ for $0.5\text{ ms}$.
>
> Determine: (a) the priority ceiling of each mutex; (b) the worst-case blocking time $B_1$, $B_2$, and $B_3$ under IPCP; and (c) whether all three tasks are schedulable using both the modified Liu-Layland test and exact RTA with blocking. *(Adapted from Buttazzo Ch. 7)*
>
> **Basis.** Uniprocessor IPCP (Highest Locker Protocol); non-nested critical sections; critical-section times included inside each task's $C_i$.
>
> **Step 1. Compute mutex priority ceilings.**
> $$C(M_{\text{CAN}}) = \max(P_1, P_3) = \max(3, 1) = 3\;(P_1)$$
> $$C(M_{\text{SPI}}) = \max(P_2, P_3) = \max(2, 1) = 2\;(P_2)$$
>
> **Step 2. Compute worst-case IPCP blocking time $B_i$ for each task.**
> - For $\tau_1$ ($P_1 = 3$): lower-priority critical sections with ceiling $\ge 3$ include only $\tau_3$ holding $M_{\text{CAN}}$ ($0.4\text{ ms}$). Thus $B_1 = 0.40\text{ ms}$.
> - For $\tau_2$ ($P_2 = 2$): lower-priority critical sections with ceiling $\ge 2$ include $\tau_3$ holding $M_{\text{CAN}}$ ($C = 3 \ge 2$, duration $0.4\text{ ms}$) and $\tau_3$ holding $M_{\text{SPI}}$ ($C = 2 \ge 2$, duration $0.5\text{ ms}$). Under IPCP, at most one blocks $\tau_2$:
>   $$B_2 = \max(0.40\text{ ms},\; 0.50\text{ ms}) = 0.50\text{ ms}$$
> - For $\tau_3$ ($P_3 = 1$, lowest priority): no lower-priority tasks exist, so $B_3 = 0.00\text{ ms}$.
>
> **Step 3. Check modified Liu-Layland test and exact RTA with blocking.**
> - $\tau_1$: $\frac{0.8}{4.0} + \frac{0.4}{4.0} = 0.300 \le 1.000$ (Pass); $R_1 = C_1 + B_1 = 0.8 + 0.4 = 1.20\text{ ms} \le 4.0\text{ ms}$.
> - $\tau_2$: $\frac{0.8}{4.0} + \frac{1.2}{6.0} + \frac{0.5}{6.0} = 0.4833 \le 0.8284$ (Pass);
>   $$R_2^{(0)} = 1.2 + 0.5 = 1.70\text{ ms} \implies R_2^{(1)} = 1.70 + \left\lceil \frac{1.70}{4.0} \right\rceil (0.8) = 2.50\text{ ms} = R_2^{(2)} \le 6.0\text{ ms}$$
> - $\tau_3$: $\frac{0.8}{4.0} + \frac{1.2}{6.0} + \frac{2.0}{12.0} + 0 = 0.5667 \le 0.7798$ (Pass);
>   $$R_3^{(0)} = 2.00\text{ ms} \implies R_3^{(1)} = 2.00 + 1(0.8) + 1(1.2) = 4.00\text{ ms} \implies R_3^{(2)} = 2.00 + \left\lceil \frac{4.0}{4.0} \right\rceil (0.8) + \left\lceil \frac{4.0}{6.0} \right\rceil (1.2) = 4.00\text{ ms} \le 12.0\text{ ms}$$
>
> > [!success] Answer
> > (a) $C(M_{\text{CAN}}) = P_1$ ($3$), $C(M_{\text{SPI}}) = P_2$ ($2$); (b) $B_1 = 0.40\text{ ms}$, $B_2 = 0.50\text{ ms}$, $B_3 = 0.00\text{ ms}$; (c) All three tasks pass both modified Liu-Layland and exact RTA ($R_1 = 1.20\text{ ms}$, $R_2 = 2.50\text{ ms}$, $R_3 = 4.00\text{ ms}$).

## 8. Self-checks

> [!question]- 1. A technician powers off an ISO 11898-2 CAN network and measures $120\ \Omega$ between `CAN_H` and `CAN_L`. What does this reading indicate?
> > [!success]- Answer
> > A healthy CAN bus has two $120\ \Omega$ termination resistors in parallel (one at each physical end of the trunk), which measures **$60\ \Omega$**. A reading of $120\ \Omega$ means one termination resistor is missing, disconnected, or the main trunk cable has an open break isolating the far terminator.

> [!question]- 2. Two CAN nodes start transmitting simultaneously: Node 1 sends ID `0x18F` and Node 2 sends ID `0x170`. Which node wins arbitration, and does the winning frame suffer any delay or corruption?
> > [!success]- Answer
> > **Node 2 (`0x170`) wins** because `0x170` (`001 0111 0000`) has a lower binary ID than `0x18F` (`001 1000 1111`); at bit ID7, Node 2 drives dominant `0` while Node 1 releases recessive `1`. Arbitration is completely non-destructive, so Node 2's frame continues with zero delay and zero corrupted bits.

> [!question]- 3. Why does CAN FD switch to a higher bit rate (e.g., $5\text{ Mbps}$) only *after* the arbitration field instead of running the entire frame at $5\text{ Mbps}$?
> > [!success]- Answer
> > During arbitration, multiple nodes transmit simultaneously, so one bit time must exceed the full round-trip cable plus transceiver propagation delay ($t_{\text{prop,min}}$). Once arbitration ends, only a single node transmits the payload and CRC. That removes the round-trip requirement and allows much shorter bit times.

> [!question]- 4. Why can EtherCAT achieve $50\text{--}100\ \mu\text{s}$ cycle times across dozens of servo drives on $100\text{ Mbps}$ Ethernet while standard switched Ethernet cannot?
> > [!success]- Answer
> > Standard Ethernet switches buffer each entire frame before forwarding (store-and-forward) and require separate frames per drive. EtherCAT sends one combined frame that each slave's hardware ESC ASIC reads and updates on the fly with $< 1\ \mu\text{s}$ forwarding delay. This eliminates switch queuing and exceeds $90\%$ payload efficiency.

> [!question]- 5. An IEEE 1588v2 PTP link has a forward delay of $700\text{ ns}$ and a reverse delay of $500\text{ ns}$ without asymmetry compensation. How much constant clock offset error remains after synchronization?
> > [!success]- Answer
> > Uncompensated path asymmetry injects an offset error equal to half the difference: $\theta_{\text{err}} = (700 - 500)/2 = 100\text{ ns}$.

> [!question]- 6. A 4-task fixed-priority RMA system has total CPU utilization $U = 82\%$, which exceeds the 4-task Liu-Layland bound $U_{\text{LL}}(4) = 75.7\%$. Must you upgrade to a faster microcontroller?
> > [!success]- Answer
> > Not necessarily. The Liu-Layland bound is sufficient but not necessary; many task sets with $U$ between $75.7\%$ and $100\%$ (especially with harmonic periods) are completely schedulable under RMA. You must run exact Response-Time Analysis (RTA) before concluding deadlines will be missed.

> [!question]- 7. Why does Priority Inheritance Protocol (PIP) fail to prevent deadlock when two tasks share two mutexes, whereas Immediate Priority Ceiling Protocol (IPCP) prevents deadlock automatically?
> > [!success]- Answer
> > Under PIP, a low-priority task keeps its low priority while holding Mutex A, allowing a high-priority task to preempt it, lock Mutex B, and then block on Mutex A (circular deadlock). Under IPCP, acquiring Mutex A immediately boosts the holder to Mutex A's ceiling, preventing any higher-priority task that shares Mutex A from preempting and acquiring Mutex B before Mutex A is released.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. CAN Bit-Timing, Cable Length, and Oscillator Tolerance
- **Spot it:** Given CAN bit rate, peripheral clock $f_{\text{clk}}$, cable length $L$, transceiver delay $t_{\text{txrx}}$, and `BRP`; asked for $t_q$, `Prop_Seg`, Sample Point, or $\Delta f / f$.
- **3-Minute Steps:**
  1. Compute $T_{\text{bit}} = 1 / f_{\text{bit}}$, $t_q = \text{BRP}/f_{\text{clk}}$, and $\text{NBT} = T_{\text{bit}}/t_q$.
  2. Compute $t_{\text{prop,min}} = 2(L/v_p + t_{\text{txrx}})$ with $v_p = 2.0 \times 10^8\text{ m/s}$ ($5\text{ ns/m}$), then $\text{Prop\_Seg} = \lceil t_{\text{prop,min}}/t_q \rceil$.
  3. Split remaining $\text{NBT} - 1 - \text{Prop\_Seg}$ into `Phase_Seg1` and `Phase_Seg2`, set $\text{SJW} \le \min(4, \text{Phase\_Seg2})$, and check $\text{SP} = (1 + \text{Prop\_Seg} + \text{Phase\_Seg1})/\text{NBT}$.
  4. Evaluate $\Delta f/f \le \min(\text{SJW}/(20\,\text{NBT}),\; \min(\text{PS1}, \text{PS2})/[2(13\,\text{NBT} - \text{PS2})])$.
- **Traps & conventions:** Forgetting the factor of **2** (round-trip) in $t_{\text{prop,min}}$ doubles the allowed cable length erroneously; always round `Prop_Seg` *up* (`ceil`).
- **Sanity check:** $\text{NBT}$ should be $8\text{--}25\ t_q$, Sample Point near $75\text{--}87.5\%$, and $\Delta f/f$ typically $0.3\%\text{--}1.0\%$.

### Pattern 2. CAN Worst-Case Frame Time and Non-Preemptive RTA
- **Spot it:** Given CAN 2.0A/2.0B message IDs, payload bytes $s_m$, periods $T_m$, and bit rate; asked for bus load or worst-case response time $R_m$.
- **3-Minute Steps:**
  1. Compute $C_m = (55 + 10s_m)\tau_{\text{bit}}$ for 11-bit CAN 2.0A (or $(80 + 10s_m)\tau_{\text{bit}}$ for 29-bit CAN 2.0B).
  2. Set $B_m = \max_{k \in lp(m)} C_k$ (0 for lowest-ID or lowest-priority check? Careful: **0 for the lowest-priority message**, max lower-priority $C_k$ for higher-priority messages!).
  3. Iterate $w_m^{(n+1)} = B_m + \sum_{j \in hp(m)} \lceil (w_m^{(n)} + \tau_{\text{bit}})/T_j \rceil C_j$ starting at $w_m^{(0)} = B_m$ until converged.
  4. Final response time $R_m = w_m + C_m \le D_m$.
- **Traps & conventions:** Lower hex ID = higher priority; do not forget $B_m$ from *lower-priority* frames (non-preemptive wire!) and do not forget $+\tau_{\text{bit}}$ inside the ceiling.
- **Sanity check:** An 8-byte CAN 2.0A frame at $500\text{ kbps}$ is always $135\text{ bits} \times 2\ \mu\text{s} = 270\ \mu\text{s}$.

### Pattern 3. EtherCAT Cycle Time and Bus Utilization
- **Spot it:** Given $N_{\text{slaves}}$, bytes per slave, cable length, ESC delay per node, and $100\text{ Mbps}$ link; asked for total cycle time or bus load.
- **3-Minute Steps:**
  1. Sum process bytes $B_{\text{data}} = N_{\text{slaves}} B_{\text{slave}}$ and add $52\text{ B}$ wire overhead (preamble/SFD 8 + Eth header 14 + EtherCAT/datagram/WKC 14 + FCS 4 + IFG 12).
  2. Compute $t_{\text{frame}} = 8 B_{\text{wire}} / (100 \times 10^6)$.
  3. Add $N_{\text{slaves}} t_{\text{esc}} + 2 L_{\text{cable}}(5\text{ ns/m})$ to get $t_{\text{total}}$, then $U = t_{\text{total}}/T_{\text{cycle}}$.
- **Traps & conventions:** Enforce the $46\text{ B}$ minimum Ethernet payload if $N_{\text{slaves}} B_{\text{slave}} + 14 < 46$; remember cable flight time is **round-trip** ($2 L_{\text{cable}}$).
- **Sanity check:** At $100\text{ Mbps}$, every $125\text{ bytes}$ takes exactly $10\ \mu\text{s}$ on the wire.

### Pattern 4. IEEE 1588v2 PTP Offset, Path Delay, and Drift Budget
- **Spot it:** Given $t_1, t_2, t_3, t_4$ timestamps or crystal ppm drift; asked for $d$, $\theta$, asymmetry error, or $T_{\text{sync,max}}$.
- **3-Minute Steps:**
  1. Compute $\Delta_1 = t_2 - t_1$ and $\Delta_2 = t_4 - t_3$.
  2. Path delay $d = (\Delta_1 + \Delta_2)/2$; offset $\theta = (\Delta_1 - \Delta_2)/2$.
  3. Asymmetry error $\theta_{\text{err}} = (d_{ms} - d_{sm})/2$; max sync interval $T_{\text{sync,max}} = \Delta t_{\max} / \delta_{\text{rel}}$.
- **Traps & conventions:** Keep negative signs on $t_4 - t_3$! When master and slave each have $\pm x\text{ ppm}$ crystals, worst-case relative drift is $2x\text{ ppm}$.
- **Sanity check:** $d$ must always be positive; verify by plugging $d$ and $\theta$ back into $t_2 = t_1 + d + \theta$.

### Pattern 5. Exact RTOS RTA and IPCP Blocking Schedulability
- **Spot it:** Given periodic tasks $(C_i, T_i, D_i)$ and optional shared mutex critical sections; asked for schedulability or worst-case response times.
- **3-Minute Steps:**
  1. Order tasks by priority (shortest $T_i$ for RMA, shortest $D_i$ for DM).
  2. If mutexes exist under IPCP, compute $C(M_k) = \max\{P_j : \tau_j \text{ uses } M_k\}$ and $B_i = \max\{c_{j,k} : P_j < P_i,\; C(M_k) \ge P_i\}$.
  3. Iterate $R_i^{(k+1)} = C_i + B_i + \sum_{j \in hp(i)} \lceil R_i^{(k)} / T_j \rceil C_j$ from $R_i^{(0)} = C_i + B_i$ until $R_i$ converges or exceeds $D_i$.
- **Traps & conventions:** Never sum multiple lower-priority critical sections under IPCP (take the **maximum** of one); always use the ceiling function $\lceil \cdot \rceil$ strictly (e.g., $\lceil 8.0 / 4.0 \rceil = 2$, not $3$).
- **Sanity check:** $R_i$ is monotonically non-decreasing at every iteration and must satisfy $C_i + B_i \le R_i \le D_i$.

## Appendix A. Formula Sheet

| Domain | Formula | Symbols and Units |
|---|---|---|
| **CAN Propagation** | $t_{\text{prop,min}} = 2(L/v_p + t_{\text{txrx}})$ | $L$ cable length ($\text{m}$), $v_p \approx 2.0 \times 10^8\text{ m/s}$, $t_{\text{txrx}}$ transceiver loop delay ($\text{s}$) |
| **CAN Bit Timing** | $t_q = \text{BRP}/f_{\text{clk}}$, $\text{NBT} = 1 + \text{Prop} + \text{PS1} + \text{PS2}$ | $t_q$ time quantum ($\text{s}$), $\text{SP} = (1 + \text{Prop} + \text{PS1})/\text{NBT}$ |
| **CAN Osc. Tolerance** | $\frac{\Delta f}{f} \le \min\!\left(\frac{\text{SJW}}{20\,\text{NBT}},\;\frac{\min(\text{PS1},\text{PS2})}{2(13\,\text{NBT}-\text{PS2})}\right)$ | $\Delta f/f$ dimensionless tolerance ($1\% = 10{,}000\text{ ppm}$) |
| **CAN 2.0A / 2.0B Max Frame** | $C_{m,\text{11b}} = (55 + 10s_m)\tau_{\text{bit}}$, $C_{m,\text{29b}} = (80 + 10s_m)\tau_{\text{bit}}$ | $s_m \in [0, 8]$ data bytes, $\tau_{\text{bit}} = 1/f_{\text{bit}}$ ($\text{s}$) |
| **CAN Exact RTA** | $w_m^{(n+1)} = B_m + \sum_{j \in hp(m)} \lceil (w_m^{(n)} + \tau_{\text{bit}})/T_j \rceil C_j$, $R_m = w_m + C_m$ | $B_m = \max_{k \in lp(m)} C_k$ non-preemptive blocking ($\text{s}$) |
| **EtherCAT Cycle Time** | $t_{\text{total}} = \frac{8(52 + N_{\text{slaves}} B_{\text{slave}})}{R_{\text{eth}}} + N_{\text{slaves}} t_{\text{esc}} + 2 L_{\text{cable}} \tau_{\text{prop}}$ | $R_{\text{eth}} = 100\text{ Mbps}$, $t_{\text{esc}}$ round-trip ESC delay ($\text{s}$) |
| **IEEE 1588v2 PTP** | $d = \frac{(t_2 - t_1) + (t_4 - t_3)}{2}$, $\theta = \frac{(t_2 - t_1) - (t_4 - t_3)}{2}$ | $d$ mean path delay ($\text{ns}$), $\theta = t_{\text{slave}} - t_{\text{master}}$ ($\text{ns}$) |
| **PTP Asymmetry & Drift** | $\theta_{\text{err}} = \frac{d_{ms} - d_{sm}}{2}$, $T_{\text{sync,max}} = \frac{\Delta t_{\max}}{\delta_{\text{rel}}}$ | $\delta_{\text{rel}}$ combined relative crystal drift (ppm $\times 10^{-6}$) |
| **RTOS Dispatch & Tick** | $t_{\text{dispatch,max}} = t_{\text{crit,max}} + t_{\text{hw\_stack}} + t_{\text{ISR}} + t_{\text{ctx}}$, $U_{\text{tick}} = C_{\text{tick}} f_{\text{tick}}$ | $t$ in $\mu\text{s}$, $f_{\text{tick}}$ tick frequency ($\text{Hz}$) |
| **Exact RTOS RTA** | $R_i^{(k+1)} = C_i + B_i + \sum_{j \in hp(i)} \lceil R_i^{(k)} / T_j \rceil C_j \le D_i$ | $C_i$ WCET, $B_i$ blocking, $T_i$ period, $D_i$ deadline ($\text{ms}$) |
| **IPCP Ceiling & Blocking** | $C(M_k) = \max\{P_j : \tau_j \text{ uses } M_k\}$, $B_i = \max\{c_{j,k} : P_j < P_i,\; C(M_k) \ge P_i\}$ | $c_{j,k}$ critical section duration of $\tau_j$ holding $M_k$ ($\text{ms}$) |
| **EDF Exact Bound** | $U = \sum_{i=1}^{n} (C_i / T_i) \le 1.0$ | Exact necessary and sufficient for independent tasks with $D_i = T_i$ |

## Appendix B. Board Traps

1. **Measuring $120\ \Omega$ on a CAN bus and calling it normal:** A properly terminated CAN trunk has *two* $120\ \Omega$ resistors in parallel and measures **$60\ \Omega$**. Reading $120\ \Omega$ means one end is unterminated or broken.
2. **Assuming higher CAN ID means higher priority:** CAN physical dominant is logic `0`, so **lower numerical IDs win arbitration** (`0x000` beats `0x7FF`).
3. **Forgetting bit stuffing in CAN timing calculations:** Ignoring NRZ stuff bits underestimates an 8-byte CAN 2.0A frame by $24\text{ bits}$ ($111\text{ bits}$ unstuffed vs. $135\text{ bits}$ worst-case stuffed, a $21.6\%$ error).
4. **Treating CAN frames as preemptive during RTA:** Once a low-priority CAN frame wins arbitration, it cannot be interrupted mid-frame, so higher-priority messages always incur non-preemptive blocking $B_m = \max_{k \in lp(m)} C_k$.
5. **Running CAN off an internal microcontroller RC oscillator:** Internal RC clocks drift $\pm 1\%\text{ to }\pm 2\%$, exceeding ISO 11898-1 limits and causing intermittent bus-off faults across temperature swings.
6. **Confusing Modbus TCP with deterministic Industrial Ethernet:** Modbus TCP runs over standard non-deterministic TCP/IP sockets and is unsuitable for closed-loop multi-axis servo synchronization.
7. **Forgetting the factor of 2 in cable round-trip delay:** Both CAN arbitration (`Prop_Seg`) and EtherCAT ring transit require round-trip wire flight time ($2L / v_p$).
8. **Using single-node ppm drift instead of relative drift in PTP budgets:** If master and slave each use $\pm 25\text{ ppm}$ crystals, worst-case relative drift is **$50\text{ ppm}$** and cuts $T_{\text{sync,max}}$ in half.
9. **Assuming failing Liu-Layland ($U > 0.693$) means unschedulable under RMA:** Liu-Layland is only a sufficient test; harmonic and well-spaced task sets routinely run safely at $85\%\text{--}100\%$ utilization when proved via exact RTA.
10. **Assuming EDF is always safer than RMA because $U \le 1.0$:** Under transient CPU overload ($U > 1.0$), EDF suffers a domino cascade in which all tasks miss deadlines, whereas RMA isolates overload to the lowest-priority tasks.
11. **Summing all lower-priority critical sections under IPCP:** IPCP guarantees at most **one** blocking critical section per job, so $B_i$ is the *maximum* qualifying critical section, never their sum.
12. **Blocking or busy-waiting inside an ISR or high-priority RTOS task:** Calling a blocking mutex inside an ISR crashes the kernel; polling in a high-priority task starves every lower-priority task permanently.

## Appendix C. Source Index and Figure Specifications

### Authoritative standards and textbooks

| Reference | Scope Used in This Pack | Sections |
|---|---|---|
| **ISO 11898-1:2015** | CAN 2.0A/2.0B and CAN FD data-link layer, bit timing, arbitration, bit stuffing, error confinement | Sections 1, 2 |
| **ISO 11898-2:2016** | High-speed CAN differential physical layer, voltage thresholds, $120\ \Omega$ termination, stub limits | Section 1 |
| **Davis, Burns, Bril, & Lukkien (2007)** | Exact worst-case CAN frame length and revised non-preemptive CAN response-time analysis | Section 2 |
| **IEC 61158 / IEC 61784-2** | Industrial Ethernet profiles: EtherCAT on-the-fly ESC ring, WKC, Distributed Clocks, PROFINET RT/IRT | Sections 3, 4 |
| **IEEE Std 1588-2019 (PTPv2.1)** | Precision Time Protocol four-timestamp exchange, path asymmetry error, Transparent Clocks | Section 4 |
| **IEEE 802.1Qbv-2015** | Time-Sensitive Networking (TSN) Time-Aware Shaper (TAS), gate control lists, guard bands | Section 3 |
| **G.C. Buttazzo (3rd ed., 2011)** | Hard real-time scheduling, RMA, DM, EDF overload behavior, exact RTA, PIP, IPCP blocking bounds | Sections 5, 6, 7 |
| **J.W.S. Liu (2000)** | Real-time operating system latency, priority-driven scheduling, and resource-access protocols | Sections 5, 6, 7 |
| **R. Barry (FreeRTOS Kernel, 2024)** | TCBs, task stacks, 4-state lifecycle, Cortex-M `SysTick`/`PendSV` context switching, deferred ISRs | Sections 5, 7 |

### Figure Specifications (`Images/`)

| File (`.webp`) | Section | Technical Content and Data Basis |
|---|---|---|
| `can-rtos-01-can-physical-bit-timing.webp` | Section 1 | ISO 11898-2 `CAN_H`/`CAN_L` differential waveform (recessive vs. dominant) and 16-$t_q$ bit-time segmentation with $87.5\%$ sample point for Worked Example 1. |
| `can-rtos-02-can-arbitration-frame.webp` | Section 2 | Non-destructive bitwise arbitration (`0x10A` vs. `0x114`) showing dominant override at bit ID4, plus CAN 2.0A vs. CAN FD frame field layout. |
| `can-rtos-03-ethercat-profinet-tsn.webp` | Section 3 | EtherCAT logical-ring on-the-fly ESC frame processing (Worked Example 3) paired with PROFINET IRT / IEEE 802.1Qbv time-sliced cycle and guard band. |
| `can-rtos-04-ptp-clock-sync.webp` | Section 4 | IEEE 1588v2 PTP four-timestamp ladder diagram ($t_1\text{--}t_4$) and sawtooth crystal drift accumulation reset at $T_{\text{sync}} = 10\text{ ms}$ for Worked Example 4. |
| `can-rtos-05-rtos-kernel-context-switch.webp` | Section 5 | Four-state RTOS task lifecycle (`Running`, `Ready`, `Blocked`, `Suspended`) and Cortex-M worst-case dispatch latency timeline ($5.871\ \mu\text{s}$) for Worked Example 5. |
| `can-rtos-06-rma-rta-edf-schedule.webp` | Section 6 | Preemptive RMA Gantt chart from $t = 0$ proving $R_3 = 8.0\text{ ms} \le 10.0\text{ ms}$ at $U = 85.0\%$ (Worked Example 6) alongside RMA vs. EDF utilization bounds. |
| `can-rtos-07-pip-pcp-blocking.webp` | Section 7 | Side-by-side timeline contrasting unbounded priority inversion vs. Immediate Priority Ceiling Protocol (IPCP) bounding $B_1 \le 0.40\text{ ms}$ for Worked Example 7. |
