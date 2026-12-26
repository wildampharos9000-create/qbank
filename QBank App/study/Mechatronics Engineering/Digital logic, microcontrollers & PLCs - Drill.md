---
type: drill-set
generated: drill_to_md
drill: mech-digital-logic-microcontrollers-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechatronics Engineering
semester: 4th Year - 1st Semester
topic: "Digital logic, microcontrollers & PLCs"
companion: "[[Digital logic, microcontrollers & PLCs - Reviewer]]"
tags:
  - drill
---
# Digital logic, microcontrollers & PLCs - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Digital logic, microcontrollers & PLCs - Reviewer]].

## Formulas from memory

> [!question]- DLF1. High-state and low-state digital logic noise margins ($NM_H$ and $NM_L$)
> $$NM_H = V_{OH} - V_{IH}, \qquad NM_L = V_{IL} - V_{OL}$$ with all thresholds in V. For $3.3\text{ V}$ CMOS, $V_{IH} \approx 0.7\,V_{DD}$ and $V_{IL} \approx 0.3\,V_{DD}$.

> [!question]- DLF2. Integer ranges for an $n$-bit unsigned binary word and an $n$-bit two's complement signed word
> Unsigned: $[0,\; 2^n - 1]$. Two's complement signed: $[-2^{n-1},\; 2^{n-1} - 1]$, where the MSB carries negative weight $-2^{n-1}$.

> [!question]- DLF3. Binary-to-Gray and Gray-to-Binary bit conversion equations
> Copy MSB ($G_{n-1} = B_{n-1}$), then for $i = n-2, \dots, 0$: $$G_i = B_{i+1} \oplus B_i, \qquad B_i = B_{i+1} \oplus G_i$$ where $\oplus$ is XOR.

> [!question]- DLF4. De Morgan's two theorems in Boolean algebra
> $$\overline{A \cdot B} = \bar{A} + \bar{B}, \qquad \overline{A + B} = \bar{A} \cdot \bar{B}$$

> [!question]- DLF5. Synchronous flip-flop minimum clock period $T_{\min}$, maximum clock frequency $f_{\max}$, and hold-time inequality
> $$T_{\min} = t_{cq,\max} + t_{\text{comb,max}} + t_{su} + t_{\text{skew}}, \qquad f_{\max} = \frac{1}{T_{\min}}$$ Hold check (independent of $T_{\text{clk}}$): $$t_{cq,\min} + t_{\text{comb,min}} \ge t_h + t_{\text{skew}}$$

> [!question]- DLF6. $n$-bit binary counter tick frequency $f_{\text{tick}}$ and full overflow period $T_{\text{overflow}}$ with prescaler $P$
> $$f_{\text{tick}} = \frac{f_{\text{clk}}}{P}, \qquad T_{\text{overflow}} = \frac{2^n}{f_{\text{tick}}}$$ with $f_{\text{clk}}, f_{\text{tick}}$ in Hz and $T_{\text{overflow}}$ in s.

> [!question]- DLF7. Microcontroller hardware timer PWM frequency $f_{\text{PWM}}$, duty cycle $D$, and bit resolution $N_{\text{PWM}}$
> $$f_{\text{PWM}} = \frac{f_{\text{clk}}}{P(ARR + 1)}, \qquad D = \frac{CCR}{ARR + 1}, \qquad N_{\text{PWM}} = \log_2(ARR + 1)\text{ bits}$$

> [!question]- DLF8. On-chip SAR ADC conversion time $t_{\text{conv}}$ and UART payload byte rate $R_{\text{byte}}$ and packet time $t_{\text{packet}}$
> $$t_{\text{conv}} = \frac{N_{\text{samp}} + N_{\text{bits}} + 0.5}{f_{\text{ADC}}}, \qquad R_{\text{byte}} = \frac{\text{Baud}}{N_{\text{bits/frame}}}, \qquad t_{\text{packet}} = \frac{N_{\text{bytes}} \cdot N_{\text{bits/frame}}}{\text{Baud}}$$ where 8N1 uses $10\text{ bits/frame}$ and 8E1 uses $11\text{ bits/frame}$.

> [!question]- DLF9. Positional discrete-time digital PID difference equation (backward Euler) for sample period $T_s$
> $$u[k] = K_p e[k] + \big(I[k-1] + K_i T_s e[k]\big) + K_d \frac{e[k] - e[k-1]}{T_s}$$ with $T_s$ in s and $e[k] = r[k] - y[k]$.

> [!question]- DLF10. PLC best-case latency, worst-case latency, and maximum guaranteed $50\%$ duty-cycle input frequency $f_{\max,\text{PLC}}$
> $$t_{\text{best}} = T_{\text{scan}} + t_{\text{in}} + t_{\text{out}}, \qquad t_{\text{worst}} = 2T_{\text{scan}} + t_{\text{in}} + t_{\text{out}}, \qquad f_{\max,\text{PLC}} = \frac{1}{2(T_{\text{scan}} + t_{\text{in}})}$$

> [!question]- DLF11. Linear engineering-unit scaling for a $4\text{--}20\text{ mA}$ loop and raw ADC count $N_{\text{raw}}$
> $$E = E_{\min} + \frac{I - 4}{16}(E_{\max} - E_{\min}) = E_{\min} + \frac{N_{\text{raw}} - N_{\min}}{N_{\max} - N_{\min}}(E_{\max} - E_{\min})$$ with $I$ in mA (live-zero baseline $4\text{ mA}$, span $16\text{ mA}$).

> [!question]- DLF12. Half-duplex RS-485 Modbus RTU character time $t_{\text{char}}$ and total polling period $T_{\text{poll}}$ across $N_{\text{slaves}}$ devices
> $$t_{\text{char}} = \frac{11}{\text{Baud}}, \qquad T_{\text{poll}} = N_{\text{slaves}}\big[(N_{\text{req}} + N_{\text{resp}})t_{\text{char}} + t_{\text{turn}} + 3.5\,t_{\text{char}}\big]$$ using standard 11-bit Modbus framing and the $3.5$-character silent gap.


## Problems with fresh numbers

### DLP1

A digital indexing controller uses logic thresholds $V_{OH} = 3.15\text{ V}$, $V_{IH} = 2.15\text{ V}$, $V_{IL} = 0.90\text{ V}$, and $V_{OL} = 0.40\text{ V}$. Its 5-bit absolute optical encoder decodes from Gray code to natural binary decimal sector $15$. Inside an 8-bit signed control loop, the position setpoint is $+50$ counts and the encoder feedback is $+59$ counts.

> [!question]- Part 1. Find the high-state noise margin $NM_H$ and low-state noise margin $NM_L$ in V.
> **Hint**
>
> $NM_H = V_{OH} - V_{IH}$ and $NM_L = V_{IL} - V_{OL}$.
>
> **Work**
>
> $NM_H = 3.15 - 2.15 = 1.00\text{ V}$; $NM_L = 0.90 - 0.40 = 0.50\text{ V}$.
>
> **Answer:** $NM_H = 1.000$ V; $NM_L = 0.5000$ V

> [!question]- Part 2. Find the shaft angle $\theta$ in degrees corresponding to sector $15$ of the 5-bit encoder.
> **Hint**
>
> $\theta = k \times (360^\circ / 2^n)$.
>
> **Work**
>
> $\Delta\theta = 360^\circ / 2^{5} = 11.250^\circ/\text{sector}$, so $\theta = 15 \times 11.250^\circ = 168.75^\circ$.
>
> **Answer:** $theta = 168.75$ deg

> [!question]- Part 3. Find the signed error $e = r - y$ and its unsigned 8-bit two's complement decimal equivalent ($2^8 + e$).
> **Hint**
>
> For a negative 8-bit two's complement integer $e$, the stored byte value is $256 + e$.
>
> **Work**
>
> $e = 50 - 59 = -9$ counts; stored 8-bit two's complement unsigned value $= 256 + (-9) = 247$.
>
> **Answer:** $e = -9.000$ counts; $byte_val = 247.0$

### DLP2

A synchronous digital controller stage uses edge-triggered D flip-flops with $t_{cq,\max} = 8.0\text{ ns}$, $t_{cq,\min} = 4.5\text{ ns}$, $t_{su} = 3.5\text{ ns}$, and $t_h = 3.0\text{ ns}$. The combinational logic between stages has $t_{\text{comb,max}} = 23.0\text{ ns}$ and $t_{\text{comb,min}} = 1.5\text{ ns}$, with worst-case clock skew $t_{\text{skew}} = 1.0\text{ ns}$. Separately, a 16-bit synchronous binary up-counter is clocked at $f_{\text{clk}} = 8\text{ MHz}$ through a divide-by-$128$ prescaler.

> [!question]- Part 1. Find the minimum clock period $T_{\min}$ (ns) and maximum clock frequency $f_{\max}$ (MHz).
> **Hint**
>
> $T_{\min} = t_{cq,\max} + t_{\text{comb,max}} + t_{su} + t_{\text{skew}}$ and $f_{\max}[\text{MHz}] = 1000 / T_{\min}[\text{ns}]$.
>
> **Work**
>
> $T_{\min} = 8.0 + 23.0 + 3.5 + 1.0 = 35.50\text{ ns}$; $f_{\max} = 1000 / 35.50 = 28.17\text{ MHz}$.
>
> **Answer:** $T_min = 35.50$ ns; $f_max = 28.17$ MHz

> [!question]- Part 2. Find the hold-time margin $(t_{cq,\min} + t_{\text{comb,min}}) - (t_h + t_{\text{skew}})$ in ns.
> **Hint**
>
> Hold margin $= t_{cq,\min} + t_{\text{comb,min}} - t_h - t_{\text{skew}}$.
>
> **Work**
>
> $\text{Hold margin} = (4.5 + 1.5) - (3.0 + 1.0) = 2.00\text{ ns}$.
>
> **Answer:** $Margin_h = 2.000$ ns

> [!question]- Part 3. For the 16-bit counter, find the tick resolution $t_{\text{tick}}$ ($\mu\text{s}$) and full overflow period $T_{\text{overflow}}$ (ms).
> **Hint**
>
> $f_{\text{tick}} = f_{\text{clk}}/P$, $t_{\text{tick}} = 1/f_{\text{tick}}$, and $T_{\text{overflow}} = 2^{16}/f_{\text{tick}}$.
>
> **Work**
>
> $f_{\text{tick}} = 8\text{ MHz} / 128 = 62.50\text{ kHz}$, $t_{\text{tick}} = 1000 / 62.50 = 16.00\ \mu\text{s}$, $T_{\text{overflow}} = 65536 / 62.50 = 1,048.576\text{ ms}$.
>
> **Answer:** $t_tick = 16.00$ us; $T_overflow = 1,048.576$ ms

### DLP3

A 32-bit microcontroller clocked at $f_{\text{clk}} = 120\text{ MHz}$ drives a $12\text{ V}$ DC motor H-bridge using a hardware timer with prescaler $P = 2$ at $f_{\text{PWM}} = 30\text{ kHz}$ to produce an average armature voltage $V_{\text{avg}} = 6.60\text{ V}$. The same MCU streams 10-byte telemetry packets over UART at $57600\text{ bps}$ (8N1 framing, $10\text{ bits/byte}$) at $400\text{ Hz}$.

> [!question]- Part 1. Find the required Auto-Reload Register value `ARR` and effective PWM resolution $N_{\text{PWM}}$ (bits).
> **Hint**
>
> $ARR + 1 = f_{\text{clk}} / (P f_{\text{PWM}})$ and $N_{\text{PWM}} = \log_2(ARR + 1)$.
>
> **Work**
>
> $ARR + 1 = (120\times 10^6) / (2 \times 30\times 10^3) = 2,000$, so $ARR = 1,999$ and $N_{\text{PWM}} = \ln(2,000)/\ln(2) = 10.97\text{ bits}$.
>
> **Answer:** $ARR = 1,999$; $N_PWM = 10.97$ bits

> [!question]- Part 2. Find the Compare Register value `CCR` needed for $V_{\text{avg}} = 6.60\text{ V}$.
> **Hint**
>
> $D = V_{\text{avg}} / V_{\text{bus}}$ and $CCR = D(ARR + 1)$.
>
> **Work**
>
> $D = 6.60 / 12 = 0.55$, so $CCR = (0.55)(2,000) = 1,100$.
>
> **Answer:** $CCR = 1,100$

> [!question]- Part 3. Find the single-packet UART transmission time $t_{\text{packet}}$ (ms) and percentage bus utilization.
> **Hint**
>
> $t_{\text{packet}} = 10 N_{\text{bytes}} / \text{Baud}$ and $\text{Utilization} = t_{\text{packet}} f_{\text{pkt}} \times 100\%$.
>
> **Work**
>
> $t_{\text{packet}} = (10 \times 10 / 57600)\times 1000 = 1.736\text{ ms}$; $\text{Utilization} = 1.736\text{ ms} \times 400\text{ Hz} / 10 = 69.44\%$.
>
> **Answer:** $t_packet = 1.736$ ms; $Utilization = 69.44$ %

### DLP4

An embedded PID loop runs at $500\text{ Hz}$ ($T_s = 0.0020\text{ s}$) with $K_p = 5.5\text{ \%/unit}$, $K_i = 30\text{ \%/(unit}\cdot\text{s)}$, and $K_d = 0.006\text{ \%}\cdot\text{s/unit}$. PWM output is clamped to $[0\%, 100\%]$ with conditional anti-windup (freezing $I[k] = I[k-1]$ whenever $u_{\text{raw}}[k] > 100\%$ with $e[k] > 0$). Starting from rest ($e[0] = 0$, $I[0] = 0$), the first three error samples are $e[1] = 18$, $e[2] = 16$, and $e[3] = 14$.

> [!question]- Part 1. At $k = 1$, find the unclamped output $u_{\text{raw}}[1]$ (\%) before saturation clamps $u_{\text{out}}[1]$ to $100\%$ and freezes $I[1] = 0\%$.
> **Hint**
>
> $u_{\text{raw}}[1] = K_p e[1] + K_i T_s e[1] + K_d (e[1] - 0)/T_s$.
>
> **Work**
>
> $P[1] = 99.00\%$, $I_{\text{cand}}[1] = 1.08\%$, $D[1] = 54.00\%$, so $u_{\text{raw}}[1] = 154.08\% > 100\%$ (clamped to $100\%$, $I[1] = 0\%$).
>
> **Answer:** $u_raw[1] = 154.08$ %

> [!question]- Part 2. At $k = 2$ (with $I[1] = 0\%$), find the derivative term $D[2]$ (\%) and output $u_{\text{out}}[2]$ (\%).
> **Hint**
>
> $D[2] = K_d (e[2] - e[1])/T_s$ (negative when error is falling), and $I[2] = 0 + K_i T_s e[2]$.
>
> **Work**
>
> $P[2] = 88.00\%$, $I[2] = 0.96\%$, $D[2] = -6.00\%$, giving $u_{\text{out}}[2] = 82.96\%$.
>
> **Answer:** $D[2] = -6.000$ %; $u_out[2] = 82.96$ %

> [!question]- Part 3. At $k = 3$, find the accumulated integral term $I[3]$ (\%) and output $u_{\text{out}}[3]$ (\%).
> **Hint**
>
> $I[3] = I[2] + K_i T_s e[3]$ and $u_{\text{out}}[3] = P[3] + I[3] + D[3]$.
>
> **Work**
>
> $P[3] = 77.00\%$, $I[3] = 0.96 + 30(0.0020)(14) = 1.80\%$, $D[3] = -6.00\%$, giving $u_{\text{out}}[3] = 72.80\%$.
>
> **Answer:** $I[3] = 1.800$ %; $u_out[3] = 72.80$ %

### DLP5

A plant PLC has a scan time $T_{\text{scan}} = 4.0\text{ ms}$, discrete input filter delay $t_{\text{in}} = 3.0\text{ ms}$, and output switching delay $t_{\text{out}} = 1.0\text{ ms}$. A $4\text{--}20\text{ mA}$ pressure transmitter calibrated for $0\text{ to }10.0\text{ bar}$ feeds a 12-bit analog input card (raw integer range $0\text{ to }4095$) currently reading $N_{\text{raw}} = 984$.

> [!question]- Part 1. Find the best-case and worst-case discrete I/O response latencies in ms.
> **Hint**
>
> $t_{\text{best}} = T_{\text{scan}} + t_{\text{in}} + t_{\text{out}}$ and $t_{\text{worst}} = 2T_{\text{scan}} + t_{\text{in}} + t_{\text{out}}$.
>
> **Work**
>
> $t_{\text{best}} = 4.0 + 3.0 + 1.0 = 8.0\text{ ms}$; $t_{\text{worst}} = 2(4.0) + 3.0 + 1.0 = 12.0\text{ ms}$.
>
> **Answer:** $t_best = 8.000$ ms; $t_worst = 12.00$ ms

> [!question]- Part 2. Find the maximum guaranteed detectable frequency $f_{\max,\text{PLC}}$ (Hz) for a $50\%$ duty-cycle proximity sensor on a standard discrete input.
> **Hint**
>
> $f_{\max,\text{PLC}} = 1 / [2(T_{\text{scan}} + t_{\text{in}})]$, converting ms to s.
>
> **Work**
>
> $f_{\max,\text{PLC}} = 1000 / [2(4.0 + 3.0)] = 71.43\text{ Hz}$.
>
> **Answer:** $f_max,PLC = 71.43$ Hz

> [!question]- Part 3. Find the analog loop current $I_{\text{loop}}$ (mA) and measured pipeline pressure $P$ (bar).
> **Hint**
>
> Span fraction $f = N_{\text{raw}}/4095$; $I = 4 + 16 f$ and $P = E_{\max} f$.
>
> **Work**
>
> $f = 984/4095 = 0.2403$; $I_{\text{loop}} = 4 + 16(0.2403) = 7.84\text{ mA}$; $P = 10.0(0.2403) = 2.40\text{ bar}$.
>
> **Answer:** $I_loop = 7.845$ mA; $P = 2.403$ bar

### DLP6

A bottling conveyor runs at $v = 0.30\text{ m/s}$ carrying bottles spaced $s = 0.20\text{ m}$ center-to-center past a photoelectric sensor. A PLC `CTU` counter counts $10$ bottles per carton. Once full, the belt stops, a `TON` timer ($100\text{ ms}$ time base) waits $t_{\text{settle}} = 0.60\text{ s}$, and a `TOF` timer ($100\text{ ms}$ time base) holds a pneumatic pusher extended for $t_{\text{push}} = 2.00\text{ s}$ before restarting the belt.

> [!question]- Part 1. Find the required integer preset values `PRE` for the settling `TON` timer and pusher `TOF` timer.
> **Hint**
>
> $\text{PRE} = t_{\text{delay}} / \text{Time base}$ (with time base in seconds).
>
> **Work**
>
> $\text{PRE}_{\text{TON}} = 0.60 / (100\times 10^{-3}) = 6$; $\text{PRE}_{\text{TOF}} = 2.00 / (100\times 10^{-3}) = 20$.
>
> **Answer:** $PRE_TON = 6.000$ ticks; $PRE_TOF = 20.00$ ticks

> [!question]- Part 2. Find the total cycle time per carton $t_{\text{cycle}}$ (s) and hourly throughput (cartons/h).
> **Hint**
>
> $t_{\text{fill}} = N_{\text{bottles}} / (v/s)$, $t_{\text{cycle}} = t_{\text{fill}} + t_{\text{settle}} + t_{\text{push}}$, and $\text{Throughput} = 3600 / t_{\text{cycle}}$.
>
> **Work**
>
> $r_{\text{bottle}} = 0.30/0.20 = 1.50\text{ bottles/s}$, $t_{\text{fill}} = 10/1.50 = 6.67\text{ s}$, $t_{\text{cycle}} = 6.67 + 0.60 + 2.00 = 9.27\text{ s}$, $\text{Throughput} = 3600/9.27 = 388.5\text{ cartons/h}$.
>
> **Answer:** $t_cycle = 9.267$ s; $Throughput = 388.5$ cartons/h

### DLP7

A central PLC polls $N_{\text{slaves}} = 16$ VFDs over a 2-wire half-duplex RS-485 Modbus RTU bus at $57600\text{ bps}$ using standard 11-bit framing (8E1). Each poll consists of an $10$-byte master request, a $t_{\text{turn}} = 9.0\text{ ms}$ slave turnaround delay, a $11$-byte slave response, and a mandatory $3.5$-character silent gap $t_{3.5}$.

> [!question]- Part 1. Find the total transaction time per VFD $t_{\text{slave}}$ (ms), including the $3.5$-character silent gap.
> **Hint**
>
> Compute $t_{\text{char}} = (11 / \text{Baud}) \times 1000\text{ ms}$, $t_{3.5} = 3.5\,t_{\text{char}}$, then $t_{\text{slave}} = (N_{\text{req}} + N_{\text{resp}})t_{\text{char}} + t_{\text{turn}} + t_{3.5}$.
>
> **Work**
>
> $t_{\text{char}} = (11/57600)\times 1000 = 0.1910\text{ ms}$, $t_{3.5} = 3.5(0.1910) = 0.668\text{ ms}$, so $t_{\text{slave}} = (10 + 11)(0.1910) + 9.0 + 0.668 = 13.68\text{ ms}$.
>
> **Answer:** $t_slave = 13.68$ ms

> [!question]- Part 2. Find the full $16$-drive polling period $T_{\text{poll}}$ (ms) and refresh frequency $f_{\text{poll}}$ (Hz).
> **Hint**
>
> $T_{\text{poll}} = N_{\text{slaves}} t_{\text{slave}}$ and $f_{\text{poll}} = 1000 / T_{\text{poll}}[\text{ms}]$.
>
> **Work**
>
> $T_{\text{poll}} = 16 \times 13.68 = 218.86\text{ ms}$; $f_{\text{poll}} = 1000 / 218.86 = 4.57\text{ Hz}$.
>
> **Answer:** $T_poll = 218.86$ ms; $f_poll = 4.569$ Hz


## Terms

> [!question]- DLT1. Noise margin ($NM_H$, $NM_L$)
> The voltage gap between what a driving logic gate guarantees ($V_{OH}, V_{OL}$) and what the receiving gate requires ($V_{IH}, V_{IL}$). Transients smaller than the noise margin are rejected without corrupting the logic bit.

> [!question]- DLT2. Gray code (unit-distance code)
> A reflected binary code in which any two consecutive numerical values differ in exactly one bit. Used on optical absolute rotary encoders to prevent multi-bit misalignment glitches.

> [!question]- DLT3. Universal logic gates
> NAND and NOR gates, so named because any Boolean logic function can be constructed using only NAND gates or only NOR gates.

> [!question]- DLT4. Latch vs. flip-flop
> A latch is level-sensitive (transparent whenever its enable is active, used in SR NAND switch debouncing), whereas a flip-flop is edge-triggered and samples its input only on a rising or falling clock edge.

> [!question]- DLT5. Metastability
> An indeterminate output voltage halfway between logic 0 and logic 1 caused by violating a flip-flop's setup time ($t_{su}$) or hold time ($t_h$) window.

> [!question]- DLT6. Moore vs. Mealy finite state machine (FSM)
> A Moore machine's outputs depend solely on its current state (glitch-free and preferred for industrial actuators); a Mealy machine's outputs depend on both current state and present inputs.

> [!question]- DLT7. Harvard vs. Von Neumann microcontroller architecture
> Harvard architecture uses separate physical buses for instructions (Flash) and data (SRAM) for simultaneous fetch and execution; Von Neumann shares a single bus for both.

> [!question]- DLT8. Priority inversion and priority inheritance (RTOS)
> Priority inversion happens when a high-priority task blocks on a mutex held by a low-priority task that is preempted by a medium-priority task. Priority inheritance fixes it by temporarily boosting the low-priority holder to the high-priority level.

> [!question]- DLT9. Integrator windup and conditional clamping
> Integrator windup is runaway growth of the PID integral accumulator $I[k]$ while the actuator is saturated, causing large overshoot. Conditional clamping freezes $I[k]$ whenever the output saturates in the same direction as the error.

> [!question]- DLT10. PLC four-stage deterministic scan cycle
> The repeating loop of Input Scan (latching terminals into the Input Image Table), Program Scan (top-to-bottom rung evaluation), Output Scan (updating physical outputs), and Housekeeping (communications and watchdog).

> [!question]- DLT11. IEC 61131-3 PLC programming languages
> Five standardized languages: Ladder Diagram (LD), Function Block Diagram (FBD), Structured Text (ST), Sequential Function Chart (SFC), and deprecated Instruction List (IL).

> [!question]- DLT12. ISA-95 automation pyramid and OPC UA
> The five-level factory hierarchy: L0 field devices, L1 control (MCU/PLC), L2 HMI/SCADA, L3 MES, and L4 ERP. OPC UA is the vendor-neutral encrypted protocol bridging OT and IT across a firewalled DMZ.


## Theory check

> [!question]- DLC1. Why do optical absolute rotary encoders etch Gray code rather than natural binary onto their disks?
> In natural binary, transitions like $7$ (`0111`) to $8$ (`1000`) flip multiple bits simultaneously, so slight sensor skew creates large false angle jumps (such as `1111` or `0000`). In Gray code, adjacent sectors differ by only one bit, limiting skew error to the old or new adjacent sector.

> [!question]- DLC2. A synchronous flip-flop pipeline fails a hold-time check by $0.8\text{ ns}$. Will cutting the clock frequency in half fix it?
> No. The hold inequality ($t_{cq,\min} + t_{\text{comb,min}} \ge t_h + t_{\text{skew}}$) does not contain $T_{\text{clk}}$. Slowing the clock fixes setup violations, whereas hold violations require adding delay on the fast data path or reducing clock skew.

> [!question]- DLC3. If you quadruple an MCU timer's PWM frequency while keeping the timer clock fixed, how many bits of PWM duty-cycle resolution do you lose?
> Exactly $2\text{ bits}$. Quadrupling $f_{\text{PWM}}$ divides $(ARR + 1)$ by $4$, and $\log_2(1/4) = -2\text{ bits}$.

> [!question]- DLC4. Why should firmware never kick (reset) a hardware watchdog timer inside a periodic timer ISR?
> If the main supervisory loop deadlocks while timer interrupts remain enabled, the ISR keeps kicking the watchdog indefinitely and masks a completely frozen machine.

> [!question]- DLC5. Why does a physically Normally Closed (NC) Stop pushbutton require an `XIC` (`-| |-`) instruction instead of `XIO` in PLC ladder logic?
> At rest, the unbroken NC circuit delivers $24\text{ V}$ (logic `1`) to the PLC input, so `XIC` evaluates TRUE and permits running. Pressing Stop or breaking a wire drops the input to `0`, turning `XIC` FALSE and stopping the machine fail-safely.

> [!question]- DLC6. What happens in a PLC program if two separate `OTE` coils in different rungs address the exact same physical output?
> Double-coil syndrome: because the PLC evaluates rungs top-to-bottom and writes the Output Image Table only during the Output Scan, the last rung always overwrites the earlier rung, making the earlier rung ineffective.

> [!question]- DLC7. A $4\text{--}20\text{ mA}$ level transmitter calibrated for $0\text{--}10\text{ m}$ reads $0.0\text{ mA}$ on a PLC analog card. Does that mean the tank is empty?
> No. An empty tank ($0\text{ m}$) outputs the live-zero baseline of $4.0\text{ mA}$. A reading of $0.0\text{ mA}$ (below $3.5\text{ mA}$) signals a broken wire, blown loop fuse, or dead transmitter.

> [!question]- DLC8. Why does RS-485 run up to $1200\text{ m}$ across a noisy factory floor where RS-232 fails past $15\text{ m}$, and where must $120\ \Omega$ resistors be installed?
> RS-485 uses differential twisted-pair signaling ($V_{D+} - V_{D-}$) that cancels common-mode EMI and ground-potential differences, whereas RS-232 is single-ended. Install $120\ \Omega$ termination resistors at the two physical trunk ends only; placing them at intermediate nodes overloads the drivers.
