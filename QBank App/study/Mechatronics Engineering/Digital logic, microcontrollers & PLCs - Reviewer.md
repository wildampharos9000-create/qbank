---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "Digital logic, microcontrollers & PLCs"
drill: mech-digital-logic-microcontrollers-and
board-subject: MD
tags:
  - mechatronics-engineering
  - digital-logic
  - microcontrollers
  - plc
  - reviewer
---
# Digital logic, microcontrollers & PLCs - Reviewer

> [!abstract] What this lesson asks for
> - Noise margins, Gray code, two's complement, and K-map minimization.
> - Flip-flop maximum clock frequency, hold-time check, and counter overflow.
> - MCU timer PWM (`ARR`, `CCR`, resolution), SAR ADC timing, and UART utilization.
> - Discrete-time PID with conditional anti-windup and RTOS priority inversion.
> - PLC scan latency, max input frequency, and $4\text{--}20\text{ mA}$ scaling.
> - Fail-safe ladder logic (`XIC`/`XIO`/`OTE`, `TON`/`TOF`/`RTO`, `CTU`/`CTD`) and Modbus RTU polling.

Full treatment, derivations and every worked step: [[Digital logic, microcontrollers & PLCs]].

## 1. Terms

- **Noise margin:** Gap between driver output and receiver input thresholds. $3.3\text{ V}$ CMOS scales with supply ($V_{IH}\approx 0.7\,V_{DD}$, $V_{IL}\approx 0.3\,V_{DD}$); $5\text{ V}$ TTL is fixed ($2.0\text{ V}$, $0.8\text{ V}$).
- **Gray code:** Adjacent values differ by one bit; prevents misalignment jumps on absolute encoders.
- **Two's complement:** Signed binary with MSB weight $-2^{n-1}$; invert bits and add $1$ to negate.
- **Universal gates:** NAND and NOR alone can build any Boolean function.
- **Latch vs. flip-flop:** Latch is level-sensitive (SR NAND debouncing); flip-flop is edge-triggered.
- **Metastability:** Indeterminate state from violating setup ($t_{su}$) or hold ($t_h$) timing.
- **Moore vs. Mealy FSM:** Moore outputs depend only on state (safe for actuators); Mealy also depends on inputs.
- **Harvard vs. Von Neumann:** Harvard separates Flash (instructions) and SRAM (data) buses; Von Neumann shares one.
- **Priority inversion:** High-priority task waits on a low-priority mutex preempted by a medium task. Priority inheritance fixes it.
- **Integrator windup:** Integral growth during actuator saturation. Conditional clamping freezes $I[k]$ when saturated in error's direction.
- **PLC scan cycle:** Input Scan (image table), Program Scan (top-to-bottom), Output Scan, and Housekeeping (comms, watchdog).
- **Fail-safe NC wiring:** Stop/E-stop/overload wire Normally Closed (`1` at rest); pressing or wire break drops input to `0`.
- **IEC 61131-3:** LD, FBD, ST, SFC, and deprecated IL.
- **ISA-95 pyramid:** L0 field, L1 control (MCU/PLC), L2 HMI/SCADA, L3 MES, L4 ERP; OPC UA bridges OT/IT via DMZ.

| Bus | Wires | Mode & Speed | Key role |
|---|---|---|---|
| **UART** | TX, RX, GND | Async full-duplex, $9.6\text{k--}1\text{M}$ | 8N1 = $10\text{ bits/byte}$ |
| **SPI** | SCLK, MOSI, MISO, CS | Sync full-duplex, $1\text{--}50\text{ MHz}$ | IMUs, ADCs, SD cards |
| **$\text{I}^2\text{C}$** | SDA, SCL, GND | Sync half-duplex, $100\text{k--}1\text{M}$ | Open-drain, pull-ups |
| **RS-485** | D+, D- pair | Diff. half-duplex, $\le 1200\text{ m}$ | Modbus RTU, $120\ \Omega$ ends |
| **CAN** | Diff. 2-wire | Multi-master, $125\text{k--}1\text{M}$ | Automotive, mobile |
| **EtherCAT** | Ind. Ethernet | $100\text{ Mbps}$, $<1\ \mu\text{s}$ jitter | Multi-axis CNC, robots |

![[digital-logic-01-gates-kmap.webp|420]]
*3.3 V CMOS thresholds and 3-variable Gray-ordered K-map minimizing $F = C + AB$. Drawn from Floyd Ch. 4 and Alciatore & Histand Ch. 6.*

## 2. Formulas

### Digital logic, codes, and sequential timing

$$NM_H=V_{OH}-V_{IH},\qquad NM_L=V_{IL}-V_{OL}$$

$$G_i=B_{i+1}\oplus B_i,\quad B_i=B_{i+1}\oplus G_i\quad(B_{n-1}=G_{n-1})$$

$$\overline{A\cdot B}=\bar{A}+\bar{B},\qquad \overline{A+B}=\bar{A}\cdot\bar{B}$$

- $n$-bit ranges: unsigned $[0,2^n-1]$; two's complement $[-2^{n-1},2^{n-1}-1]$.

![[digital-logic-02-flipflops-fsm.webp|420]]
*D flip-flop timing ($t_{su}, t_h, t_{cq}$) and 4-state Moore FSM for a drill press. Drawn from Floyd Ch. 7 and Cetinkunt Ch. 8.*

$$T_{\min}=t_{cq,\max}+t_{\text{comb,max}}+t_{su}+t_{\text{skew}},\qquad f_{\max}=\frac{1}{T_{\min}}$$

$$t_{cq,\min}+t_{\text{comb,min}}\ge t_h+t_{\text{skew}},\qquad f_{\text{tick}}=\frac{f_{\text{clk}}}{P},\qquad T_{\text{overflow}}=\frac{2^n}{f_{\text{tick}}}$$

- With $t$ in ns, $f_{\max}\text{ [MHz]}=1000/T_{\min}\text{ [ns]}$. Hold check is independent of $T_{\text{clk}}$.

### Microcontrollers, digital PID, and serial links

![[digital-logic-03-mcu-peripherals.webp|420]]
*Harvard MCU architecture and timer PWM waveform (`ARR = 3599`, `CCR = 1350`). Drawn from Bolton Ch. 13, 14 and Alciatore & Histand Ch. 7.*

$$f_{\text{PWM}}=\frac{f_{\text{clk}}}{P(ARR+1)},\qquad D=\frac{CCR}{ARR+1},\qquad N_{\text{PWM}}=\log_2(ARR+1)$$

$$t_{\text{conv}}=\frac{N_{\text{samp}}+N_{\text{bits}}+0.5}{f_{\text{ADC}}},\qquad R_{\text{byte}}=\frac{\text{Baud}}{N_{\text{bits/frame}}},\qquad t_{\text{pkt}}=\frac{N_{\text{bytes}}N_{\text{bits/frame}}}{\text{Baud}}$$

- `ARR` is zero-indexed. 8N1 UART uses $10\text{ bits/frame}$; 8E1 Modbus RTU uses $11$.

![[digital-logic-04-rtos-pid-flow.webp|420]]
*Digital PID with conditional anti-windup and Worked Example 4 output steps. Drawn from Bolton Ch. 19 and Cetinkunt Ch. 9.*

$$P[k]=K_p e[k],\quad I[k]=I[k-1]+K_i T_s e[k],\quad D[k]=K_d\frac{e[k]-e[k-1]}{T_s},\quad u_{\text{raw}}[k]=P+I+D$$

- Use $-(y[k]-y[k-1])/T_s$ on $D[k]$ to prevent setpoint derivative kick.

### PLCs and industrial fieldbuses

![[digital-logic-05-plc-scan-cycle.webp|420]]
*Four-stage PLC scan cycle and worst-case 2-scan I/O latency. Drawn from Petruzella Ch. 5 and Bolton Ch. 20.*

$$t_{\text{best}}=T_{\text{scan}}+t_{\text{in}}+t_{\text{out}},\qquad t_{\text{worst}}=2T_{\text{scan}}+t_{\text{in}}+t_{\text{out}},\qquad f_{\max,\text{PLC}}=\frac{1}{2(T_{\text{scan}}+t_{\text{in}})}$$

$$E=E_{\min}+\frac{I-4}{16}(E_{\max}-E_{\min})=E_{\min}+\frac{N_{\text{raw}}-N_{\min}}{N_{\max}-N_{\min}}(E_{\max}-E_{\min})$$

- $4\text{--}20\text{ mA}$ span is $16\text{ mA}$ ($12\text{ mA}=50\%$; $<3.5\text{ mA}$ flags open wire).

![[digital-logic-06-ladder-timers.webp|420]]
*Stop-dominant seal-in rung (XIC for NC Stop) and TON vs. TOF waveforms. Drawn from Petruzella Ch. 6, 7 and Bolton Ch. 20.*

$$\text{PRE}=\frac{t_{\text{delay}}}{\text{Time base}},\qquad t_{\text{char}}=\frac{11}{\text{Baud}},\qquad T_{\text{poll}}=N_{\text{slaves}}\big[(N_{\text{req}}+N_{\text{resp}})t_{\text{char}}+t_{\text{turn}}+3.5\,t_{\text{char}}\big]$$

- `XIC` (`-| |-`) is TRUE if bit is `1`; `XIO` (`-|/|-`) if `0`. `TON` resets on FALSE; `TOF` holds `DN=1` until `ACC=PRE`; `RTO` retains `ACC` until `RES`.

## 3. Worked answers

**1. Gray code, two's complement, K-map.** Gray `1101`; 8-bit $e=45-63=-18$; $F=\sum m(1,3,5,6,7)$.
- $B=1,0,0,1=(1001)_2=9_{10}$
- $\theta=9\times(360^\circ/16)=\boxed{202.50^\circ}$
- $+18=(0001\ 0010)_2\to\text{inv } (1110\ 1101)_2+1=\boxed{(1110\ 1110)_2=\text{0xEE}}$
- Quad $m(1,3,5,7)\to C$, pair $m(6,7)\to AB\Rightarrow\boxed{F=C+AB}$

**2. Flip-flop timing & 16-bit counter.** $t_{cq}=6.5/4.0\text{ ns}$, $t_{\text{comb}}=18.0/2.0\text{ ns}$, $t_{su}=3.5\text{ ns}$, $t_h=2.5\text{ ns}$, $t_{\text{skew}}=1.0\text{ ns}$; $8\text{ MHz}$, $P=64$.
- $T_{\min}=6.5+18.0+3.5+1.0=\boxed{29.00\text{ ns}}$
- $f_{\max}=1000/29.00=\boxed{34.48\text{ MHz}}$
- Hold: $4.0+2.0=6.0\text{ ns}\ge 2.5+1.0=3.5\text{ ns}$ ($\boxed{\text{pass, }2.5\text{ ns margin}}$)
- $f_{\text{tick}}=8\text{ MHz}/64=\boxed{125\text{ kHz}}$, $t_{\text{tick}}=\boxed{8.00\ \mu\text{s}}$
- $T_{\text{overflow}}=2^{16}/125{,}000\text{ Hz}=\boxed{524.288\text{ ms}}$

**3. MCU PWM & UART.** $72\text{ MHz}$, $P=1$, $f_{\text{PWM}}=20\text{ kHz}$, $V_{\text{bus}}=24\text{ V}$, $V_{\text{avg}}=9.00\text{ V}$; 12 B, 8N1, $115{,}200\text{ bps}$, $500\text{ Hz}$.
- $ARR+1=72\times10^6/(1\times20\times10^3)=3600\Rightarrow\boxed{ARR=3599}$
- $N_{\text{PWM}}=\log_2(3600)=\boxed{11.81\text{ bits}}$
- $D=9.00/24.0=0.375\Rightarrow CCR=0.375(3600)=\boxed{1350}$
- $t_{\text{pkt}}=(12\times10)/115{,}200=\boxed{1.042\text{ ms}}$
- $\text{Util}=(1.0417/2.00)\times100\%=\boxed{52.08\%}$

**4. Digital PID (anti-windup).** $T_s=0.002\text{ s}$, $K_p=4.5$, $K_i=50$, $K_d=0.005$, clamp $[0\%,100\%]$, $e=[15,12,8]$.
- $k=1$: $67.50+1.50+37.50=106.50\%\Rightarrow\boxed{u_{\text{out}}=100.0\%,\;I[1]=0.00\%}$
- $k=2$: $54.00+1.20-7.50=47.70\%\Rightarrow\boxed{u_{\text{out}}=47.70\%,\;I[2]=1.20\%}$
- $k=3$: $36.00+2.00-10.00=28.00\%\Rightarrow\boxed{u_{\text{out}}=28.00\%,\;I[3]=2.00\%}$

**5. PLC scan & $4\text{--}20\text{ mA}$ scaling.** $T_{\text{scan}}=8.5\text{ ms}$, $t_{\text{in}}=3.0\text{ ms}$, $t_{\text{out}}=5.0\text{ ms}$; 12-bit, $0\text{--}16\text{ bar}$, $N_{\text{raw}}=2457$.
- $t_{\text{best}}=8.5+3.0+5.0=\boxed{16.5\text{ ms}}$; $t_{\text{worst}}=2(8.5)+3.0+5.0=\boxed{25.0\text{ ms}}$
- $f_{\max,\text{PLC}}=1/[2(8.5+3.0)\times10^{-3}]=\boxed{43.48\text{ Hz}}$
- $f=2457/4095=0.6000\Rightarrow I=4+0.6(16)=\boxed{13.60\text{ mA}}$, $P=\boxed{9.60\text{ bar}}$

**6. Bottle-cartoning ladder.** $v=0.40\text{ m/s}$, $s=0.25\text{ m}$, $12$/carton, `TON` $0.50\text{ s}$, `TOF` $1.50\text{ s}$, base $10\text{ ms}$.
- `C5:0.PRE` $=\boxed{12}$; `T4:0.PRE` $=0.50/0.01=\boxed{50}$; `T4:1.PRE` $=1.50/0.01=\boxed{150}$
- $\text{Belt\_Run}=\text{Sys\_Run}\cdot\overline{\text{C5:0/DN}}\cdot\overline{\text{T4:1/DN}}$; $\text{Pusher\_Sol}=\text{T4:1/DN}$
- $t_{\text{fill}}=12/(0.40/0.25)=7.50\text{ s}\Rightarrow t_{\text{cycle}}=7.50+0.50+1.50=\boxed{9.50\text{ s}}$
- $\text{Throughput}=3600/9.50=\boxed{378.9\text{ cartons/h}}$

**7. Modbus RTU polling.** $12$ slaves, $19{,}200\text{ bps}$ (11 bits/char), $N_{\text{req}}=8$, $N_{\text{resp}}=13$, $t_{\text{turn}}=10.0\text{ ms}$.
- $t_{\text{char}}=11/19{,}200=\boxed{0.5729\text{ ms}}$; $t_{3.5}=3.5(0.5729)=\boxed{2.005\text{ ms}}$
- $t_{\text{slave}}=(8+13)(0.5729)+10.0+2.005=\boxed{24.04\text{ ms}}$
- $T_{\text{poll}}=12(24.036\text{ ms})=\boxed{288.44\text{ ms}}$; $f_{\text{poll}}=\boxed{3.47\text{ Hz}}$

## 4. Traps

1. **K-map column order:** Use Gray order (`00, 01, 11, 10`) and power-of-two groups only.
2. **$3.3\text{ V}$ MCU to $5\text{ V}$ CMOS:** $5\text{ V}$ CMOS needs $V_{IH}=3.5\text{ V}$; add a level shifter.
3. **$t_h$ inside $f_{\max}$:** Only $t_{cq,\max},t_{\text{comb,max}},t_{su},t_{\text{skew}}$ set $T_{\min}$; slowing the clock never fixes hold violations.
4. **Zero-indexed `ARR`:** Counting $0$ to `ARR` takes `ARR + 1` ticks per cycle.
5. **UART baud divided by $8$:** Divide by frame bits ($10$ for 8N1; $11$ for 8E1 Modbus).
6. **Watchdog kicked in ISR:** Kick only in the main loop so a frozen main loop resets.
7. **PID windup:** Freeze $I[k]$ when output saturates in the same direction as error.
8. **`XIO` on NC Stop:** Unpressed NC Stop is `1`; program it as `XIC` (`-| |-`).
9. **Double-coil syndrome:** Two `OTE` coils on one address let only the last rung win.
10. **Fast pulses on standard PLC input:** Signals above $1/[2(T_{\text{scan}}+t_{\text{in}})]$ need a High-Speed Counter (HSC).
11. **$4\text{--}20\text{ mA}$ divided by $20$:** Active span is $16\text{ mA}$ ($12\text{ mA}=50\%$, not $60\%$).
12. **Terminating middle RS-485 nodes:** Place $120\ \Omega$ resistors only at the two trunk ends.
