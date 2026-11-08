# ME 414 PS1 — State-by-State Solving Guide

## Conventions

y1, y2, y3 = extraction fractions, per 1 kg main steam.
hf, vf, sf = saturated liquid. hg, vg, sg = saturated vapor.
OFWH numbered in feedwater flow order: OFWH1 = first one the condensate meets (lowest P).
CFWH numbered the same way: CFWH1 = lowest P.

Rules used in the tags below:

- same pressure line = no pressure drop given, so the state inherits P from whatever it joins.
- isentropic turbine: s_out = s_in. Test s vs sg at exit P. s > sg → superheated, interpolate on s. s < sg → wet, x = (s − sf)/sfg, h = hf + x·hfg.
- pump: wp = vf(P_out − P_in), vf at pump inlet. h_out = h_in + wp. One pump before every OFWH.
- OFWH exit = saturated liquid at that heater's P. Table value, known before any y.
- CFWH, TTD = 0: tube exit at T = Tsat(shell P) but still at line P → h = hf(T) + vf(T)(P_line − Psat). Shell exit (drain) = saturated liquid at shell P.
- throttle: h unchanged, x = (h − hf)/hfg at the new P, s rises.
- Solve heaters highest P first. One unknown each time.

---

# CASE 1 — one OFWH

![[ME414_PS1_Case1_Schematic.png]]

![[ME414_PS1_Case1_Ts.png]]

Given: P1 = 15 MPa, T1 = 600 C, P2 = 4 MPa, T3 = 600 C, P4 = 10 kPa.

### State 1
P1 = 15 MPa
T1 = 600 C
m = 1
s1 = table
h1 = table

### State 2
P2 = 4 MPa
T2 = from table at (P2, s2)
m = y1 (extraction to OFWH1)
s2 = s1 (isentropic)
h2 = table
hf2 = save for later (OFWH1 exit)
vf2 = save for later (pump after OFWH1)

### State 3
P3 = P2 (same pressure line, reheater outlet)
T3 = 600 C
m = 1 − y1
s3 = table
h3 = table

### State 4
P4 = 10 kPa
T4 = Tsat
m = 1 − y1
s4 = s3 (isentropic)
x4 = (s4 − sf)/sfg
h4 = hf + x4·hfg
hf4 = save for later (condenser exit)
vf4 = save for later (pump after condenser)

### State 5
P5 = P4 (same pressure line)
T5 = Tsat
m = 1 − y1
h5 = hf4
v5 = vf4

### State 6
P6 = P2 (same pressure line, mix at OFWH1)
T6 = —
m = 1 − y1
wp1 = v5(P6 − P5) (pump after condenser)
h6 = h5 + wp1

### State 7
P7 = P2 (same pressure line, OFWH1 exit = sat liquid)
T7 = Tsat
m = 1
h7 = hf2
v7 = vf2

### State 8
P8 = P1 (same pressure line)
T8 = —
m = 1
wp2 = v7(P8 − P7) (pump after OFWH1)
h8 = h7 + wp2

### Solve
OFWH1: y1·h2 + (1 − y1)h6 = h7 → y1 = (h7 − h6)/(h2 − h6)
qA = (h1 − h8) + (1 − y1)(h3 − h2)
qR = (1 − y1)(h4 − h5)
wT = (h1 − h2) + (1 − y1)(h3 − h4)
wP = (1 − y1)wp1 + wp2

---

# CASE 2 — three OFWH, extraction before reheat

![[ME414_PS1_Case2_Schematic.png]]

![[ME414_PS1_Case2_Ts.png]]

Given: P1 = 15 MPa, T1 = 600 C, P2 = 4 MPa (extract + reheat), T3 = 600 C, extractions at 1 MPa and 0.2 MPa, Pcond = 10 kPa.
OFWH1 = 0.2 MPa, OFWH2 = 1 MPa, OFWH3 = 4 MPa.

### State 1
P1 = 15 MPa
T1 = 600 C
m = 1
s1 = table
h1 = table

### State 2
P2 = 4 MPa
T2 = from table at (P2, s2)
m = y1 (extraction to OFWH3, taken before reheater)
s2 = s1
h2 = table
hf2 = save for later (OFWH3 exit)
vf2 = save for later (pump after OFWH3)

### State 3
P3 = P2 (same pressure line, reheater outlet)
T3 = 600 C
m = 1 − y1
s3 = table
h3 = table

### State 4
P4 = 1 MPa
T4 = from table at (P4, s4)
m = y2 (extraction to OFWH2)
s4 = s3 (same expansion line)
h4 = table
hf4 = save for later (OFWH2 exit)
vf4 = save for later (pump after OFWH2)

### State 5
P5 = 0.2 MPa
T5 = from table at (P5, s5)
m = y3 (extraction to OFWH1)
s5 = s3 (same expansion line, extractions do not change it)
h5 = table
hf5 = save for later (OFWH1 exit)
vf5 = save for later (pump after OFWH1)

### State 6
P6 = 10 kPa
T6 = Tsat
m = 1 − y1 − y2 − y3
s6 = s3 (same expansion line)
x6 = (s6 − sf)/sfg
h6 = hf + x6·hfg
hf6 = save for later (condenser exit)
vf6 = save for later (pump after condenser)

### State 7
P7 = P6 (same pressure line)
T7 = Tsat
m = 1 − y1 − y2 − y3
h7 = hf6
v7 = vf6

### State 8
P8 = P5 (same pressure line, mix at OFWH1)
T8 = —
m = 1 − y1 − y2 − y3
wpA = v7(P8 − P7) (pump after condenser)
h8 = h7 + wpA

### State 9
P9 = P5 (OFWH1 exit = sat liquid)
T9 = Tsat
m = 1 − y1 − y2
h9 = hf5
v9 = vf5

### State 10
P10 = P4 (same pressure line, mix at OFWH2)
T10 = —
m = 1 − y1 − y2
wpB = v9(P10 − P9) (pump after OFWH1)
h10 = h9 + wpB

### State 11
P11 = P4 (OFWH2 exit = sat liquid)
T11 = Tsat
m = 1 − y1
h11 = hf4
v11 = vf4

### State 12
P12 = P2 (same pressure line, mix at OFWH3)
T12 = —
m = 1 − y1
wpC = v11(P12 − P11) (pump after OFWH2)
h12 = h11 + wpC

### State 13
P13 = P2 (OFWH3 exit = sat liquid)
T13 = Tsat
m = 1
h13 = hf2
v13 = vf2

### State 14
P14 = P1 (same pressure line)
T14 = —
m = 1
wpD = v13(P14 − P13) (pump after OFWH3)
h14 = h13 + wpD

### Solve
OFWH3: y1·h2 + (1 − y1)h12 = h13 → y1 = (h13 − h12)/(h2 − h12)
OFWH2: y2·h4 + (1 − y1 − y2)h10 = (1 − y1)h11 → y2 = (1 − y1)(h11 − h10)/(h4 − h10)
OFWH1: y3·h5 + (1 − y1 − y2 − y3)h8 = (1 − y1 − y2)h9 → y3 = (1 − y1 − y2)(h9 − h8)/(h5 − h8)
qA = (h1 − h14) + (1 − y1)(h3 − h2)
qR = (1 − y1 − y2 − y3)(h6 − h7)
wT = (h1 − h2) + (1 − y1)(h3 − h4) + (1 − y1 − y2)(h4 − h5) + (1 − y1 − y2 − y3)(h5 − h6)
wP = (1 − y1 − y2 − y3)wpA + (1 − y1 − y2)wpB + (1 − y1)wpC + wpD

---

# CASE 3 — three OFWH, all extractions after reheat

![[ME414_PS1_Case3_Schematic.png]]

![[ME414_PS1_Case3_Ts.png]]

Given: P1 = 15 MPa, T1 = 600 C, reheat at 4 MPa to 600 C (no extraction there), extractions at 2 MPa, 0.5 MPa, 0.1 MPa, Pcond = 10 kPa.
OFWH1 = 0.1 MPa, OFWH2 = 0.5 MPa, OFWH3 = 2 MPa.

### State 1
P1 = 15 MPa
T1 = 600 C
m = 1
s1 = table
h1 = table

### State 2
P2 = 4 MPa
T2 = from table at (P2, s2)
m = 1 (no extraction here, full flow to reheater)
s2 = s1
h2 = table

### State 3
P3 = P2 (same pressure line, reheater outlet)
T3 = 600 C
m = 1
s3 = table
h3 = table

### State 4
P4 = 2 MPa
T4 = from table at (P4, s4)
m = y1 (extraction to OFWH3)
s4 = s3
h4 = table
hf4 = save for later (OFWH3 exit)
vf4 = save for later (pump after OFWH3)

### State 5
P5 = 0.5 MPa
T5 = from table at (P5, s5)
m = y2 (extraction to OFWH2)
s5 = s3 (same expansion line)
h5 = table
hf5 = save for later (OFWH2 exit)
vf5 = save for later (pump after OFWH2)

### State 6
P6 = 0.1 MPa
T6 = from table at (P6, s6)
m = y3 (extraction to OFWH1)
s6 = s3 (same expansion line)
h6 = table — check sg@0.1 MPa first, this one sits barely above it, still superheated
hf6 = save for later (OFWH1 exit)
vf6 = save for later (pump after OFWH1)

### State 7
P7 = 10 kPa
T7 = Tsat
m = 1 − y1 − y2 − y3
s7 = s3
x7 = (s7 − sf)/sfg
h7 = hf + x7·hfg
hf7 = save for later (condenser exit)
vf7 = save for later (pump after condenser)

### State 8
P8 = P7 (same pressure line)
T8 = Tsat
m = 1 − y1 − y2 − y3
h8 = hf7
v8 = vf7

### State 9
P9 = P6 (same pressure line, mix at OFWH1)
T9 = —
m = 1 − y1 − y2 − y3
wpA = v8(P9 − P8) (pump after condenser)
h9 = h8 + wpA

### State 10
P10 = P6 (OFWH1 exit = sat liquid)
T10 = Tsat
m = 1 − y1 − y2
h10 = hf6
v10 = vf6

### State 11
P11 = P5 (same pressure line, mix at OFWH2)
T11 = —
m = 1 − y1 − y2
wpB = v10(P11 − P10) (pump after OFWH1)
h11 = h10 + wpB

### State 12
P12 = P5 (OFWH2 exit = sat liquid)
T12 = Tsat
m = 1 − y1
h12 = hf5
v12 = vf5

### State 13
P13 = P4 (same pressure line, mix at OFWH3)
T13 = —
m = 1 − y1
wpC = v12(P13 − P12) (pump after OFWH2)
h13 = h12 + wpC

### State 14
P14 = P4 (OFWH3 exit = sat liquid)
T14 = Tsat
m = 1
h14 = hf4
v14 = vf4

### State 15
P15 = P1 (same pressure line)
T15 = —
m = 1
wpD = v14(P15 − P14) (pump after OFWH3)
h15 = h14 + wpD

### Solve
OFWH3: y1·h4 + (1 − y1)h13 = h14 → y1 = (h14 − h13)/(h4 − h13)
OFWH2: y2 = (1 − y1)(h12 − h11)/(h5 − h11)
OFWH1: y3 = (1 − y1 − y2)(h10 − h9)/(h6 − h9)
qA = (h1 − h15) + (h3 − h2) — reheat unweighted, nothing was extracted before it
qR = (1 − y1 − y2 − y3)(h7 − h8)
wT = (h1 − h2) + (h3 − h4) + (1 − y1)(h4 − h5) + (1 − y1 − y2)(h5 − h6) + (1 − y1 − y2 − y3)(h6 − h7)
wP = (1 − y1 − y2 − y3)wpA + (1 − y1 − y2)wpB + (1 − y1)wpC + wpD

---

# CASE 4 — two OFWH

![[ME414_PS1_Case4_Schematic.png]]

![[ME414_PS1_Case4_Ts.png]]

Given: P1 = 15 MPa, T1 = 600 C, P2 = 4 MPa (extract + reheat), T3 = 600 C, extraction at 0.5 MPa, Pcond = 10 kPa.
OFWH1 = 0.5 MPa, OFWH2 = 4 MPa.

### State 1
P1 = 15 MPa
T1 = 600 C
m = 1
s1 = table
h1 = table

### State 2
P2 = 4 MPa
T2 = from table at (P2, s2)
m = y1 (extraction to OFWH2, before reheater)
s2 = s1
h2 = table
hf2 = save for later (OFWH2 exit)
vf2 = save for later (pump after OFWH2)

### State 3
P3 = P2 (same pressure line, reheater outlet)
T3 = 600 C
m = 1 − y1
s3 = table
h3 = table

### State 4
P4 = 0.5 MPa
T4 = from table at (P4, s4)
m = y2 (extraction to OFWH1)
s4 = s3
h4 = table
hf4 = save for later (OFWH1 exit)
vf4 = save for later (pump after OFWH1)

### State 5
P5 = 10 kPa
T5 = Tsat
m = 1 − y1 − y2
s5 = s3
x5 = (s5 − sf)/sfg
h5 = hf + x5·hfg
hf5 = save for later (condenser exit)
vf5 = save for later (pump after condenser)

### State 6
P6 = P5 (same pressure line)
T6 = Tsat
m = 1 − y1 − y2
h6 = hf5
v6 = vf5

### State 7
P7 = P4 (same pressure line, mix at OFWH1)
T7 = —
m = 1 − y1 − y2
wpA = v6(P7 − P6) (pump after condenser)
h7 = h6 + wpA

### State 8
P8 = P4 (OFWH1 exit = sat liquid)
T8 = Tsat
m = 1 − y1
h8 = hf4
v8 = vf4

### State 9
P9 = P2 (same pressure line, mix at OFWH2)
T9 = —
m = 1 − y1
wpB = v8(P9 − P8) (pump after OFWH1)
h9 = h8 + wpB

### State 10
P10 = P2 (OFWH2 exit = sat liquid)
T10 = Tsat
m = 1
h10 = hf2
v10 = vf2

### State 11
P11 = P1 (same pressure line)
T11 = —
m = 1
wpC = v10(P11 − P10) (pump after OFWH2)
h11 = h10 + wpC

### Solve
OFWH2: y1·h2 + (1 − y1)h9 = h10 → y1 = (h10 − h9)/(h2 − h9)
OFWH1: y2 = (1 − y1)(h8 − h7)/(h4 − h7)
qA = (h1 − h11) + (1 − y1)(h3 − h2)
qR = (1 − y1 − y2)(h5 − h6)
wT = (h1 − h2) + (1 − y1)(h3 − h4) + (1 − y1 − y2)(h4 − h5)
wP = (1 − y1 − y2)wpA + (1 − y1)wpB + wpC

---

# CASE 5 — two CFWH, drains cascaded BACKWARD

![[ME414_PS1_Case5_Schematic.png]]

![[ME414_PS1_Case5_Ts.png]]

Given: same extractions as Case 4 (4 MPa before reheat, 0.5 MPa after), Pcond = 10 kPa, TTD = 0, drains throttled backward, one pump only.
CFWH1 = 0.5 MPa, CFWH2 = 4 MPa.
No mixing, so the feedwater never has to sit at an extraction pressure — pump once straight to 15 MPa, then run it through both tube sides. That is why there is only one pump here.

### State 1
P1 = 15 MPa
T1 = 600 C
m = 1
s1 = table
h1 = table

### State 2
P2 = 4 MPa
T2 = from table at (P2, s2)
m = y1 (extraction to CFWH2 shell)
s2 = s1
h2 = table
hf2 = save for later (CFWH2 drain)
vf2 = save for later (tube-side correction at CFWH2)
Tsat2 = save for later (TTD = 0 sets the tube exit T)

### State 3
P3 = P2 (same pressure line, reheater outlet)
T3 = 600 C
m = 1 − y1
s3 = table
h3 = table

### State 4
P4 = 0.5 MPa
T4 = from table at (P4, s4)
m = y2 (extraction to CFWH1 shell)
s4 = s3
h4 = table
hf4 = save for later (CFWH1 drain)
vf4 = save for later (tube-side correction at CFWH1)
Tsat4 = save for later

### State 5
P5 = 10 kPa
T5 = Tsat
m = 1 − y1 − y2
s5 = s3
x5 = (s5 − sf)/sfg
h5 = hf + x5·hfg
hf5 = save for later (condenser exit)
vf5 = save for later (pump after condenser)

### State 6
P6 = P5 (same pressure line)
T6 = Tsat
m = 1 − y1 − y2
h6 = hf5
v6 = vf5

### State 7
P7 = P1 (straight to boiler pressure, no intermediate mixing pressure needed)
T7 = ~T6
m = 1 (all drains return to the condenser, so this pump carries everything)
wp = v6(P7 − P6) (pump after condenser, the only pump)
h7 = h6 + wp
s7 = s6

### State 8
P8 = P1 (line pressure, tube side does not drop)
T8 = Tsat4 (TTD = 0 at CFWH1)
m = 1
h8 = hf4 + vf4(P8 − P4) (compressed liquid)
s8 = sf4

### State 9
P9 = P1 (line pressure)
T9 = Tsat2 (TTD = 0 at CFWH2)
m = 1
h9 = hf2 + vf2(P9 − P2)
s9 = sf2
(this is the boiler inlet)

### State 10
P10 = P2 (CFWH2 drain = sat liquid at its own shell P)
T10 = Tsat2
m = y1
h10 = hf2
s10 = sf2

### State 11
P11 = P4 (throttled backward into CFWH1 shell)
T11 = Tsat4
m = y1
h11 = h10 (throttle, isenthalpic)
x11 = (h11 − hf4)/hfg4 (it flashes, that vapor heats CFWH1)
s11 = sf4 + x11·sfg4 (entropy rises, throttle is irreversible)

### State 12
P12 = P4 (CFWH1 combined drain = sat liquid)
T12 = Tsat4
m = y1 + y2
h12 = hf4
s12 = sf4

### State 13
P13 = P5 (throttled backward into condenser)
T13 = Tsat@10 kPa
m = y1 + y2
h13 = h12 (throttle, isenthalpic)
x13 = (h13 − hf5)/hfg5
s13 = sf5 + x13·sfg5

### Solve
CFWH2 (whole exchanger): y1·h2 + h8 = y1·h10 + h9 → y1 = (h9 − h8)/(h2 − h10)
CFWH1 (shell gets the extraction plus the cascaded drain):
y2·h4 + y1·h11 + h7 = (y1 + y2)h12 + h8 → y2 = [(h8 − h7) + y1(h12 − h11)]/(h4 − h12)
qA = (h1 − h9) + (1 − y1)(h3 − h2)
qR = (1 − y1 − y2)(h5 − h6) + (y1 + y2)(h13 − h6) — two streams enter the condenser
wT = (h1 − h2) + (1 − y1)(h3 − h4) + (1 − y1 − y2)(h4 − h5)
wP = wp

---

# CASE 6 — two CFWH, drains pumped FORWARD

![[ME414_PS1_Case6_Schematic.png]]

![[ME414_PS1_Case6_Ts.png]]

Given: same extractions and TTD = 0, but each drain gets its own pump back into the line right after its own heater.
CFWH1 = 0.5 MPa, CFWH2 = 4 MPa.
Only (1 − y1 − y2) reaches the condenser, so the main pump carries only that. The line's mass grows toward the boiler.

### State 1
P1 = 15 MPa
T1 = 600 C
m = 1
s1 = table
h1 = table

### State 2
P2 = 4 MPa
T2 = from table at (P2, s2)
m = y1 (extraction to CFWH2 shell)
s2 = s1
h2 = table
hf2 = save for later (CFWH2 drain)
vf2 = save for later (drain pump after CFWH2)
Tsat2 = save for later

### State 3
P3 = P2 (same pressure line, reheater outlet)
T3 = 600 C
m = 1 − y1
s3 = table
h3 = table

### State 4
P4 = 0.5 MPa
T4 = from table at (P4, s4)
m = y2 (extraction to CFWH1 shell)
s4 = s3
h4 = table
hf4 = save for later (CFWH1 drain)
vf4 = save for later (drain pump after CFWH1)
Tsat4 = save for later

### State 5
P5 = 10 kPa
T5 = Tsat
m = 1 − y1 − y2
s5 = s3
x5 = (s5 − sf)/sfg
h5 = hf + x5·hfg
hf5 = save for later
vf5 = save for later

### State 6
P6 = P5 (same pressure line)
T6 = Tsat
m = 1 − y1 − y2
h6 = hf5
v6 = vf5

### State 7
P7 = P1 (straight to boiler pressure, no mixing pressure needed)
T7 = ~T6
m = 1 − y1 − y2 (only the condensate fraction goes through this pump)
wpMain = v6(P7 − P6) (pump after condenser)
h7 = h6 + wpMain

### State 8
P8 = P1 (line pressure)
T8 = Tsat4 (TTD = 0 at CFWH1)
m = 1 − y1 − y2
h8 = hf4 + vf4(P8 − P4)
s8 = sf4

### State 9
P9 = P4 (CFWH1 drain = sat liquid)
T9 = Tsat4
m = y2
h9 = hf4
s9 = sf4

### State 10
P10 = P1 (pumped forward to line pressure)
T10 = Tsat4
m = y2
wpD1 = vf4(P10 − P9) (drain pump after CFWH1)
h10 = h9 + wpD1 → equals h8, TTD = 0 makes the drain match the line

### State 11
P11 = P1 (mixing point, both streams identical)
T11 = Tsat4
m = 1 − y1 (line picks up y2 here)
h11 = h8 = h10 (no balance needed, zero entropy generated)

### State 12
P12 = P1 (line pressure)
T12 = Tsat2 (TTD = 0 at CFWH2)
m = 1 − y1
h12 = hf2 + vf2(P12 − P2)
s12 = sf2

### State 13
P13 = P2 (CFWH2 drain = sat liquid)
T13 = Tsat2
m = y1
h13 = hf2
s13 = sf2

### State 14
P14 = P1 (pumped forward to line pressure)
T14 = Tsat2
m = y1
wpD2 = vf2(P14 − P13) (drain pump after CFWH2)
h14 = h13 + wpD2 → equals h12

### State 15
P15 = P1 (mixing point, boiler inlet)
T15 = Tsat2
m = 1 (line fully reunited)
h15 = h12 = h14

### Solve
CFWH2: y1·h2 + (1 − y1)h11 = y1·h13 + (1 − y1)h15 → y1 = (h15 − h11)/[(h2 − h13) + (h15 − h11)]
CFWH1: y2·h4 + (1 − y1 − y2)h7 = y2·h9 + (1 − y1 − y2)h8 → y2 = (1 − y1)(h8 − h7)/[(h4 − h9) + (h8 − h7)]
qA = (h1 − h15) + (1 − y1)(h3 − h2)
qR = (1 − y1 − y2)(h5 − h6) — only one stream, unlike Case 5
wT = (h1 − h2) + (1 − y1)(h3 − h4) + (1 − y1 − y2)(h4 − h5)
wP = (1 − y1 − y2)wpMain + y2·wpD1 + y1·wpD2

---

# Closing block, all cases

wnet = wT − wP
n_th = wnet/qA
n_carnot = 1 − TL/TH, TH = 600 C in K, TL = Tsat condenser in K
n_II = n_th/n_carnot
BWR = wP/wT
WR = wnet/wT = 1 − BWR
HR = 3600/n_th
SSC = 3600/wnet

Check: qA − qR = wnet. Gap over ~0.5 kJ/kg means a mass fraction is mis-weighted, not rounding.
