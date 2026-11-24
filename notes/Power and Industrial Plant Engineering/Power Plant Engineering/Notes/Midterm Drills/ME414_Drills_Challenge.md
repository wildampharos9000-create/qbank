---
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
type: note
---

# ME 414 — Challenge Problems (Lessons 1–4)

> [!info] What this is
> 20 fully situational, multi-part problems, each with several itemized unknowns that chain — one part's answer feeds the next, the way the problem sets do. The last two (C19, C20) are deliberately cross-lesson: a diesel plant sized against a variable load, and a steam plant carried from cycle efficiency through boiler fuel to annual plant factors. Work each problem end to end on paper before opening its answer block. Steam properties use IAPWS-IF97; small rounding differences are expected.
>
> **The givens are described, not labelled.** Every number arrives by what it physically is rather than by its symbol, and assigning it — this enthalpy to which state point, this ratio to which pair of quantities, this pressure to gauge or absolute — is the first half of each problem. The unknowns are asked for the same way. A misassigned given propagates cleanly through the chain and produces a plausible wrong answer, so check what each number *is* before you compute with it.
>
> These are harder than the problem sets in places, on purpose. If a part stalls, the worked key shows the full chain so you can find the exact link that broke.

---

## C1 — Simple Rankine cycle, complete workup

Steam reaches a turbine at 6 MPa and 500 °C, carrying 3422.2 kJ/kg and 6.8803 kJ/kg·K, and expands with no friction and no heat loss into a condenser held at 10 kPa. At that pressure the saturated liquid carries 0.6493 kJ/kg·K, 191.83 kJ/kg and 0.001010 m³/kg, and the change from liquid to vapour adds 7.5009 kJ/kg·K and 2392.8 kJ/kg. Find: **(a)** how wet the exhaust is and the enthalpy it carries; **(b)** the work taken out at the turbine and the work put back in at the pump; **(c)** the heat taken in at the boiler and thrown away at the condenser; **(d)** the net work and the fraction of the heat input it represents; **(e)** how close that fraction comes to the ceiling set by the cycle's own temperature limits, and the steam needed per kilowatt-hour; **(f)** the net power if 40 kg/s is circulated.

> [!success]- Worked answer — C1
> **(a)** $x_2=\dfrac{6.8803-0.6493}{7.5009}=0.8307$; $h_2=191.83+0.8307(2392.8)=2179.5$ kJ/kg.
> **(b)** $w_T=3422.2-2179.5=1242.7$ kJ/kg; $w_P=v_f(P_2-P_1)=0.001010(6000-10)=6.05$ kJ/kg.
> **(c)** $h_4=191.83+6.05=197.88$; $q_A=3422.2-197.88=3224.3$ kJ/kg; $q_R=2179.5-191.83=1987.7$ kJ/kg.
> **(d)** $w_{net}=1242.7-6.05=1236.6$ kJ/kg; $\eta_{th}=1236.6/3224.3=\mathbf{38.35\%}$.
> **(e)** $T_L=319.0$ K, $T_H=773.15$ K, $\eta_{Carnot}=0.5874$; $\eta_{II}=0.3835/0.5874=\mathbf{65.29\%}$. $SSC=3600/1236.6=\mathbf{2.911}$ kg/kWh.
> **(f)** $\dot W=40(1236.6)=49{,}464$ kW $=\mathbf{49.46}$ MW.

## C2 — Reheat Rankine cycle

Steam leaves the boiler at 10 MPa and 500 °C carrying 3373.7 kJ/kg and 6.5966 kJ/kg·K, expands to 1 MPa where it holds about 2783.0 kJ/kg, returns to the boiler to be brought up to 500 °C again at 3478.5 kJ/kg and 7.7622 kJ/kg·K, then expands to 10 kPa — the same condenser data as C1. The liquid leaving the condenser occupies 0.001010 m³/kg. Find: **(a)** how wet the steam is where it finally leaves the turbine, and its enthalpy; **(b)** the work taken out before the return to the boiler, after it, and in total; **(c)** the total heat charged to the cycle, the net work, and their ratio; **(d)** the steam needed per kilowatt-hour.

> [!success]- Worked answer — C2
> **(a)** $x_4=\dfrac{7.7622-0.6493}{7.5009}=0.9483$; $h_4=191.83+0.9483(2392.8)=2460.9$ kJ/kg.
> **(b)** $w_{HP}=3373.7-2783.0=590.7$; $w_{LP}=3478.5-2460.9=1017.6$; $w_T=\mathbf{1608.3}$ kJ/kg.
> **(c)** $w_P=0.001010(10000-10)=10.09$; $h_6=201.9$; $q_A=(3373.7-201.9)+(3478.5-2783.0)=3867.3$ kJ/kg; $w_{net}=1608.3-10.09=1598.3$ kJ/kg; $\eta_{th}=1598.3/3867.3=\mathbf{41.33\%}$.
> **(d)** $SSC=3600/1598.3=\mathbf{2.252}$ kg/kWh. Note the efficiency gain over C1's simpler cycle.

## C3 — Regenerative cycle, one open feedwater heater

Steam leaves the boiler at 8 MPa and 480 °C carrying 3348.4 kJ/kg and 6.6586 kJ/kg·K. Part of it is drawn off partway down the turbine at 0.7 MPa and sent to a chamber where it mixes directly with the feedwater; the remainder carries on to a condenser at 8 kPa. At 0.7 MPa the saturated liquid holds 1.9922 kJ/kg·K, 697.22 kJ/kg and 0.001108 m³/kg, with the liquid-to-vapour change adding 4.7158 kJ/kg·K and 2064.9 kJ/kg; at 8 kPa the corresponding figures are 0.5926, 173.86 and 0.001008, with the change adding 7.6361 and 2403.1. The mixing chamber discharges saturated liquid at its own pressure. Find: **(a)** how wet the drawn-off steam is and the enthalpy it carries; **(b)** the same two for the steam reaching the condenser; **(c)** the fraction of the boiler's output that had to be drawn off; **(d)** the work out at the turbine, the work into both pumps, and the net; **(e)** the heat charged at the boiler and the fraction of it converted.

> [!success]- Worked answer — C3
> **(a)** $x_2=\dfrac{6.6586-1.9922}{4.7158}=0.9895$; $h_2=697.22+0.9895(2064.9)=2740.5$ kJ/kg.
> **(b)** $x_3=\dfrac{6.6586-0.5926}{7.6361}=0.7944$; $h_3=173.86+0.7944(2403.1)=2082.8$ kJ/kg.
> **(c)** Pump 1: $w_{P1}=0.001008(700-8)=0.70$; $h_6=174.56$. Heater out $h_7=697.22$. $y=\dfrac{697.22-174.56}{2740.5-174.56}=\mathbf{0.2037}$.
> **(d)** $w_T=(3348.4-2740.5)+(1-0.2037)(2740.5-2082.8)=607.9+523.7=1131.6$ kJ/kg. Pump 2: $w_{P2}=0.001108(8000-700)=8.09$; total $w_P=(1-0.2037)(0.70)+8.09=8.64$ kJ/kg. $w_{net}=\mathbf{1123.0}$ kJ/kg.
> **(e)** $h_8=697.22+8.09=705.31$; $q_A=3348.4-705.31=2643.1$ kJ/kg; $\eta_{th}=1123.0/2643.1=\mathbf{42.49\%}$. Regeneration beats both C1 and C2.

## C4 — Boiler performance, full rating

A boiler with water inside its tubes turns out 9000 kg/hr of steam at 2.0 MPa, of which 3% is still liquid. At that pressure the saturated liquid carries 908.79 kJ/kg and the change to vapour adds 1890.7 kJ/kg. Its water enters at 30 °C carrying 125.74 kJ/kg. It presents 200 m² of surface to its gases, and is fed 1450 kg/hr of coal releasing 21,000 kJ/kg. Find: **(a)** the enthalpy of the steam it makes and the heat each kilogram of water absorbs; **(b)** the figure rescaling that absorption to a 100 °C basis and the water mass that basis corresponds to; **(c)** the horsepower actually being developed; **(d)** the horsepower its surface entitles it to be called, and how the two compare; **(e)** the fraction of the coal's release reaching the steam.

> [!success]- Worked answer — C4
> **(a)** $h_s=908.79+0.97(1890.7)=2742.8$ kJ/kg; $\Delta h=2742.8-125.74=2617.0$ kJ/kg.
> **(b)** $FE=2617.0/2257=1.1595$; $EE=9000(1.1595)=\mathbf{10{,}435.6}$ kg/hr.
> **(c)** $Q_s=9000(2617.0)=23{,}553{,}000$ kJ/hr; Developed BoHP $=23{,}553{,}000/35{,}322=\mathbf{666.82}$ hp.
> **(d)** Rated BoHP $=200/0.91=219.78$ hp; %Rating $=666.82/219.78\times100=\mathbf{303.4\%}$.
> **(e)** $\eta_{BO}=\dfrac{23{,}553{,}000}{1450(21{,}000)}\times100=\mathbf{77.35\%}$.

## C5 — Boiler energy audit by accounting for losses

A coal boiler burns fuel releasing 25,000 kJ/kg. Its gases leave at 180 °C into surroundings at 30 °C. Every kilogram of fuel produces 18 kg of gas that carries no moisture, holding 1.005 kJ per kilogram per degree. 5% of the fuel's mass is hydrogen and 2% is water already present in it. Everything radiated from the casing plus whatever cannot be traced is taken together as 1.5%. Find: **(a)** the energy carried out by the dry gas; **(b)** the energy carried out by the water that combustion creates; **(c)** the energy carried out by the water the fuel brought with it; **(d)** the boiler efficiency arrived at by subtracting the losses.

> [!success]- Worked answer — C5
> $\Delta T=150$ °C.
> **(a)** $L_1=\dfrac{18(1.005)(150)}{25000}\times100=\mathbf{10.85\%}$.
> **(b)** $L_2=\dfrac{9(0.05)[584+1.005(150)]}{25000}\times100=\mathbf{1.32\%}$.
> **(c)** $L_3=\dfrac{0.02[584+1.005(150)]}{25000}\times100=\mathbf{0.06\%}$.
> **(d)** $\eta=100-(10.85+1.32+0.06+1.5)=\mathbf{86.26\%}$.

## C6 — Steam nozzle, throat analysis

A nozzle receives 7256 kg/hr of steam at 2.5 MPa with no liquid in it, carrying 2803.1 kJ/kg and 6.2536 kJ/kg·K, and the flow arrives with negligible speed. At the narrowest section the pressure has fallen to 0.459 of the inlet value, that is 1.1475 MPa, where the saturated liquid holds 2.198 kJ/kg·K and 789.0 kJ/kg, the change to vapour adds 4.377 kJ/kg·K and 1985.0 kJ/kg, and dry vapour occupies 0.1712 m³/kg. Find: **(a)** how wet the steam is at that section and the enthalpy it carries; **(b)** the volume each kilogram occupies there; **(c)** the speed it has reached; **(d)** the area and diameter of that section.

> [!success]- Worked answer — C6
> $\dot m=7256/3600=2.0156$ kg/s.
> **(a)** $x_t=\dfrac{6.2536-2.198}{4.377}=0.9266$; $h_t=789.0+0.9266(1985.0)=2628.2$ kJ/kg.
> **(b)** $v_t=x_t v_g=0.9266(0.1712)=0.1586$ m³/kg.
> **(c)** $V_t=\sqrt{2000(2803.1-2628.2)}=\mathbf{591.4}$ m/s.
> **(d)** $A_t=\dot m v_t/V_t=2.0156(0.1586)/591.4=5.406\times10^{-4}$ m² $=\mathbf{5.216}$ cm²; $d_t=\sqrt{4A_t/\pi}=\mathbf{25.77}$ mm.

## C7 — Steam engine, complete performance

An engine takes steam on both sides of its piston, bore 0.30 m and stroke 0.40 m, turning at 300 rpm, its indicator diagram averaging 650 kPa over the stroke; neglect the rod. A brake on the shaft reads 4.5 kN·m. Steam is supplied at 2800 kg/hr carrying 2900 kJ/kg, leaves at 2300 kJ/kg, and the water equivalent to that exhaust carries 420 kJ/kg. Find: **(a)** the volume swept per second; **(b)** the power developed in the cylinder and the power reaching the shaft; **(c)** the difference between them and their ratio; **(d)** the fraction of the energy charged to the steam that reaches the shaft.

> [!success]- Worked answer — C7
> **(a)** $V_D=\dfrac{\pi D^2 L N}{2}=\dfrac{\pi(0.30)^2(0.40)(300/60)}{2}=0.2827$ m³/s.
> **(b)** $P_{ind}=650(0.2827)=183.78$ kW; $P_b=\dfrac{2\pi T N}{60}=\dfrac{2\pi(4.5)(300)}{60}=141.37$ kW.
> **(c)** $P_f=183.78-141.37=42.41$ kW; $e_m=141.37/183.78=\mathbf{76.92\%}$.
> **(d)** $\dot m_s=2800/3600=0.7778$ kg/s; $e_{tb}=\dfrac{141.37}{0.7778(2900-420)}=\mathbf{7.33\%}$ (indicated thermal efficiency 9.53% for comparison).

## C8 — Condenser, cooling water and vacuum

A surface condenser receives 5.5 kg/s of exhaust steam carrying 2400 kJ/kg and discharges it as liquid at 180 kJ/kg. The water sent through its tubes leaves 10 °C warmer than it entered. The shell sits at 92 mmHg absolute, while the steam exhausting into it has a saturation pressure of 76 mmHg at its own temperature; the barometer reads 760 mmHg. Find: **(a)** the heat thrown away; **(b)** the cooling water required; **(c)** how close the shell comes to the deepest vacuum its exhaust temperature permits; **(d)** the kilograms of cooling water per kilogram of steam.

> [!success]- Worked answer — C8
> **(a)** $Q=5.5(2400-180)=\mathbf{12{,}210}$ kW.
> **(b)** $M_w=\dfrac{12{,}210}{4.187(10)}=\mathbf{291.6}$ kg/s.
> **(c)** $e_v=\dfrac{760-92}{760-76}\times100=\mathbf{97.66\%}$.
> **(d)** ratio $=291.6/5.5=\mathbf{53.0}$ kg water per kg steam.

## C9 — Chimney design

A 40 m stack carries 12 kg/s of flue gas at 573 K away into air at 300 K, the barometer reading 101.325 kPa, with both air and gas taking $R=0.287$ kJ/kg·K. The gas actually moves at 40% of the speed the draft head alone would give it. Find: **(a)** how much a cubic metre of the outside air and of the flue gas each weigh; **(b)** the head driving the flow, expressed in mm of water; **(c)** the volume of gas passing per second; **(d)** the speed the head alone would produce and the speed actually reached; **(e)** the diameter the stack must have.

> [!success]- Worked answer — C9
> **(a)** $\rho_a=101.325/(0.287\times300)=1.1768$; $\rho_g=101.325/(0.287\times573)=0.6161$ kg/m³.
> **(b)** $h_w=(\rho_a-\rho_g)H=(1.1768-0.6161)(40)=\mathbf{22.428}$ mm water.
> **(c)** $Q_g=\dfrac{m_g R_g T_g}{P}=\dfrac{12(0.287)(573)}{101.325}=\mathbf{19.48}$ m³/s.
> **(d)** $V_t=\sqrt{2g(h_w/\rho_g)}$ with $h_w$ as a water column of $0.022428$ m: $V_t=\mathbf{26.72}$ m/s; $V_a=0.4(26.72)=\mathbf{10.69}$ m/s.
> **(e)** $D=\sqrt{4Q_g/(\pi V_a)}=\sqrt{4(19.48)/(\pi\times10.69)}=\mathbf{1.523}$ m.

## C10 — Natural draft and fan power

A boiler vents through a 45 m stack, its gas at 563 K leaving into air at 303 K. A fan set before the furnace pushes 15 m³/s of air against a resistance of 200 Pa, and 65% of the power it is given reaches the air. Find: **(a)** the draft the stack would produce with no fan at all, in mm of water; **(b)** the power the fan must be supplied.

> [!success]- Worked answer — C10
> **(a)** $Z_w=353H\left(\dfrac1{T_a}-\dfrac1{T_g}\right)=353(45)\left(\dfrac1{303}-\dfrac1{563}\right)=\mathbf{24.211}$ mm water.
> **(b)** $P_{fan}=\dfrac{Q\,\Delta P}{\eta}=\dfrac{15(200)}{0.65}=4615$ W $=\mathbf{4.615}$ kW.

## C11 — Variable load, daily curve to annual factors

Through one day a station carries 60 MW for 6 hours, 90 MW for 4, 120 MW for another 4, 90 MW for 4 more, and 70 MW for the last 6. The units installed at the site total 150 MW. Find: **(a)** the day's energy; **(b)** the level it would have held had that energy been spread evenly; **(c)** the ratio of that level to the highest it actually reached; **(d)** the energy over a year of such days; **(e)** the capacity standing above the worst instant of the day; **(f)** the fraction of the year's theoretical maximum output actually produced.

> [!success]- Worked answer — C11
> **(a)** $E=60(6)+90(4)+120(4)+90(4)+70(6)=360+360+480+360+420=\mathbf{1980}$ MWh.
> **(b)** avg $=1980/24=\mathbf{82.5}$ MW.
> **(c)** $LF=82.5/120=\mathbf{68.75\%}$.
> **(d)** $E_{ann}=1980(365)=722{,}700$ MWh $=\mathbf{722.7}$ GWh.
> **(e)** Reserve $=150-120=\mathbf{30}$ MW.
> **(f)** Capacity factor $=\dfrac{722{,}700}{150\times8760}\times100=\mathbf{55.0\%}$.

## C12 — Multi-consumer diversity, connected load, and sizing

Four classes of customer are served. Each class's own busiest instant, the factor by which its members' separate peaks overshoot that instant, and the fraction of its connected equipment drawing power at it, are: (1800 kW, 1.15, 0.75), (2500 kW, 1.10, 0.85), (6000 kW, 1.20, 0.95), (1200 kW, 1.30, 0.65). Across the four classes the separate peaks overshoot the station's own peak by a factor of 1.4. The station averages 55% of its peak through the year. Find: **(a)** the sum of the four classes' coincident demands; **(b)** the station's peak; **(c)** the total continuous rating of all equipment served; **(d)** the year's energy; **(e)** the capacity to install if 20% is to stand above the peak.

> [!success]- Worked answer — C12
> **(a)** Coincident per class $=$ max demand ÷ group diversity: $1800/1.15=1565.2$; $2500/1.10=2272.7$; $6000/1.20=5000$; $1200/1.30=923.1$. Sum $=\mathbf{9761.0}$ kW.
> **(b)** Station max demand $=9761.0/1.4=\mathbf{6972.2}$ kW.
> **(c)** Connected per class $=$ max demand ÷ demand factor: $2400+2941.2+6315.8+1846.2=\mathbf{13{,}503.1}$ kW.
> **(d)** avg $=6972.2(0.55)=3834.7$ kW; $E_{ann}=3834.7(8760)=\mathbf{33.592}$ million kWh.
> **(e)** Installed $=6972.2(1.20)=\mathbf{8366.6}$ kW.

## C13 — Interconnection benefit

One station never exceeds 45 MW and has 50 MW of units installed; a second never exceeds 30 MW and has 32 MW installed. Tied together, the sum of their separate peaks overshoots the combined peak by a factor of 1.15. Find: **(a)** the combined peak; **(b)** the capacity of the pair; **(c)** the capacity standing above the combined peak; **(d)** the capacity that would have stood above their peaks had they stayed separate; **(e)** the difference the tie buys.

> [!success]- Worked answer — C13
> **(a)** Combined peak $=(45+30)/1.15=\mathbf{65.22}$ MW.
> **(b)** Total capacity $=50+32=\mathbf{82}$ MW.
> **(c)** Interconnected reserve $=82-65.22=\mathbf{16.78}$ MW.
> **(d)** Separate reserve $=(50-45)+(32-30)=\mathbf{7}$ MW.
> **(e)** Extra margin $=16.78-7=\mathbf{9.78}$ MW — the diversity of the two load curves is what frees it up.

## C14 — Capacity/use factor, hours, and fuel

A plant with 30 MW of units installed produced, over the year, 52% of what it would have made running flat out for all 8760 hours; counting only the hours it was actually turning, it produced 66% of what those hours allowed. It is charged 10,000 kJ of coal energy for every kilowatt-hour it sends out, and its coal releases 25,000 kJ/kg. Find: **(a)** how long it ran; **(b)** the year's energy; **(c)** the coal burned over the year; **(d)** the level it would have held had its energy been spread evenly over the whole year.

> [!success]- Worked answer — C14
> **(a)** hours $=8760\times\dfrac{0.52}{0.66}=\mathbf{6902}$ hr.
> **(b)** $E_{ann}=30{,}000(8760)(0.52)=136{,}656{,}000$ kWh $=\mathbf{136.66}$ million kWh.
> **(c)** coal $=\dfrac{E_{ann}\times HR}{HHV}=\dfrac{136.656\times10^6(10{,}000)}{25{,}000}=54.66\times10^6$ kg $=\mathbf{54.66}$ million kg/yr.
> **(d)** avg $=30{,}000(0.52)=\mathbf{15{,}600}$ kW.

## C15 — Diesel engine, full performance

A six-cylinder engine of 0.30 m bore and 0.38 m stroke fires once every two revolutions and turns at 500 rpm, its indicator diagram averaging 700 kPa. Of what the cylinders develop, 83% reaches the shaft; of what reaches the shaft, 92% reaches the terminals. Its fuel weighs 0.86 times as much as water and is burned at 85.3 kg/hr. Find: **(a)** the volume swept per second; **(b)** the power developed in the cylinders and the power at the shaft; **(c)** the power lost between them and the power at the terminals; **(d)** the heating value the ASME correlation returns for that fuel; **(e)** the fraction of the fuel's energy reaching the shaft, and reaching the terminals; **(f)** the fuel required per shaft kilowatt-hour.

> [!success]- Worked answer — C15
> **(a)** $V_D=\dfrac{\pi}{4}D^2 L\dfrac{N}{2}c=\dfrac{\pi}{4}(0.30)^2(0.38)\dfrac{500/60}{2}(6)=0.6715$ m³/s.
> **(b)** $IP=700(0.6715)=470.06$ kW; $BP=0.83(470.06)=390.15$ kW.
> **(c)** $FP=470.06-390.15=79.91$ kW; $EP=0.92(390.15)=358.94$ kW.
> **(d)** $°API=141.5/0.86-131.5=33.05$; $Q_h=41{,}130+139.6(33.05)=45{,}742$ kJ/kg.
> **(e)** $\dot m_f=85.3/3600=0.02369$ kg/s; $e_{tb}=\dfrac{390.15}{0.02369(45{,}742)}=\mathbf{36.0\%}$; $e_{tc}=\dfrac{358.94}{0.02369(45{,}742)}=\mathbf{33.12\%}$.
> **(f)** $BSFC=85.3/390.15=\mathbf{0.2186}$ kg/kWh.

## C16 — Diesel at altitude, what stays fixed

An engine that makes 3.0 MW at its shaft at sea level, where 85% of what its cylinders develop reaches that shaft, is installed 2000 m up. Take the standard lapse rates of 1 inHg and 3.6 °F per 1000 ft, with 1 m = 3.2808 ft. Find: **(a)** the elevation in feet; **(b)** the barometric pressure and absolute temperature at the site; **(c)** the combined correction factor; **(d)** the derated output obtained by scaling the rating directly; **(e)** the power the cylinders developed at sea level and the power lost to friction there; **(f)** the shaft power obtained instead by scaling only the cylinder power and holding the friction loss fixed.

> [!success]- Worked answer — C16
> **(a)** $h=2000(3.2808)=6561.6$ ft.
> **(b)** $B=29.92-6561.6/1000=23.358$ inHg; $T=520-3.6(6561.6)/1000=496.38$ °R.
> **(c)** factor $=(23.358/29.92)\sqrt{496.38/520}=0.7628$.
> **(d)** $P_e=3.0(0.7628)=\mathbf{2.288}$ MW (treating the rating as brake power scaled directly).
> **(e)** $IP_1=3.0/0.85=3.614$ MW; $FP=3.614-3.0=0.614$ MW.
> **(f)** $IP_2=3.614(0.7628)=2.757$ MW; $BP_2=2.757-0.614=\mathbf{2.142}$ MW. The two estimates bracket the true derating; state which assumption you used.

## C17 — Diesel with waste-heat recovery

An engine delivers 2.0 MW at its shaft while burning 480 kg/hr of fuel that releases 43,000 kJ/kg when its combustion water is condensed out. 26% of the fuel's energy leaves with the exhaust, and a boiler placed in that exhaust captures 60% of it, raising water from 400 kJ/kg to steam at 2760 kJ/kg. Find: **(a)** the rate at which chemical energy enters; **(b)** the fraction of it reaching the shaft; **(c)** the energy leaving with the exhaust; **(d)** the energy the boiler captures; **(e)** the steam it raises, per second and per hour.

> [!success]- Worked answer — C17
> **(a)** $Q_{fuel}=(480/3600)(43{,}000)=\mathbf{5733.3}$ kW.
> **(b)** $e_{tb}=2000/5733.3=\mathbf{34.88\%}$.
> **(c)** $Q_{exh}=0.26(5733.3)=\mathbf{1490.7}$ kW.
> **(d)** $Q_{rec}=0.60(1490.7)=\mathbf{894.4}$ kW.
> **(e)** $\dot m_s=894.4/(2760-400)=0.379$ kg/s $=\mathbf{1364}$ kg/hr.

## C18 — Diesel heat balance, full accounting

An engine burns 520 kg/hr of fuel releasing 43,500 kJ/kg and delivers 2100 kW at its shaft. The water circulating through its jackets flows at 25 kg/s and leaves 18 °C warmer than it entered. It takes in 22 kilograms of air for every kilogram of fuel, and the resulting gas, holding 1.05 kJ per kilogram per degree, leaves at 360 °C into surroundings at 30 °C. Find: **(a)** the rate at which chemical energy enters; **(b)** the shaft output as a percentage of it; **(c)** the energy leaving in the jacket water and its percentage; **(d)** the energy leaving with the gas and its percentage; **(e)** what remains unaccounted and its percentage.

> [!success]- Worked answer — C18
> **(a)** $Q_{fuel}=(520/3600)(43{,}500)=\mathbf{6283.3}$ kW.
> **(b)** $BP\%=2100/6283.3=\mathbf{33.42\%}$.
> **(c)** $Q_{cool}=25(4.187)(18)=1884.2$ kW $=\mathbf{29.99\%}$.
> **(d)** $\dot m_g=(520/3600)(1+22)=3.322$ kg/s; $Q_{exh}=3.322(1.05)(360-30)=1151.2$ kW $=\mathbf{18.32\%}$.
> **(e)** $Q_{other}=6283.3-2100-1884.2-1151.2=1148.0$ kW $=\mathbf{18.27\%}$. The four shares sum to 100%.

## C19 — Cross-lesson: a diesel plant sized to a variable load

A diesel station carries 800 kW for 8 hours of the day, 1500 kW for 10, and 600 kW for the remaining 6. The units installed total 2000 kW. At the worst instant of the day, 82% of what the cylinders develop reaches the shaft, and the plant consumes 0.24 kg of fuel for every shaft kilowatt-hour. Find: **(a)** the day's energy; **(b)** the level it would have held had that energy been spread evenly, and the ratio of that level to the highest reached; **(c)** the year's energy; **(d)** the power the cylinders must develop at that worst instant; **(e)** the day's fuel; **(f)** the year's fuel in tonnes; **(g)** the fraction of the year's theoretical maximum output actually produced.

> [!success]- Worked answer — C19
> **(a)** $E=800(8)+1500(10)+600(6)=6400+15{,}000+3600=\mathbf{25{,}000}$ kWh.
> **(b)** avg $=25{,}000/24=1041.7$ kW; $LF=1041.7/1500=\mathbf{69.44\%}$.
> **(c)** $E_{ann}=25{,}000(365)=9.125$ million kWh.
> **(d)** $IP_{peak}=1500/0.82=\mathbf{1829.3}$ kW.
> **(e)** fuel $=0.24(25{,}000)=\mathbf{6000}$ kg/day.
> **(f)** annual $=6000(365)=2{,}190{,}000$ kg $=\mathbf{2190}$ tonnes/yr.
> **(g)** capacity factor $=\dfrac{9.125\times10^6}{2000\times8760}\times100=\mathbf{52.08\%}$.

## C20 — Cross-lesson: steam plant from cycle to annual coal

A steam plant circulates water through a cycle in which each kilogram absorbs 3200 kJ at the boiler and yields a net 1200 kJ, and the plant sends 60 MW out to the grid. The boiler passes on 87% of the energy released by its coal, which holds 26,000 kJ/kg. Over the year the plant produces 75% of what it would have made running flat out the whole time. Find: **(a)** the fraction of the cycle's heat converted to net work; **(b)** the steam circulated; **(c)** the heat the cycle draws; **(d)** the coal fed, per second and per hour; **(e)** the fraction of the coal's energy reaching the grid; **(f)** the coal energy charged per kilowatt-hour sent out; **(g)** the year's energy; **(h)** the year's coal in tonnes.

> [!success]- Worked answer — C20
> **(a)** $\eta_{cycle}=1200/3200=\mathbf{37.5\%}$.
> **(b)** $\dot m_s=60{,}000/1200=\mathbf{50.0}$ kg/s.
> **(c)** $Q_{steam}=50(3200)=160{,}000$ kW $=\mathbf{160.0}$ MW.
> **(d)** $\dot m_f=\dfrac{160{,}000}{0.87(26{,}000)}=7.073$ kg/s $=\mathbf{25{,}464}$ kg/hr.
> **(e)** $\eta_{overall}=0.375(0.87)=\mathbf{32.62\%}$.
> **(f)** $HR=3600/0.3262=\mathbf{11{,}034.5}$ kJ/kWh.
> **(g)** $E_{ann}=60{,}000(8760)(0.75)=394.2$ million kWh.
> **(h)** annual coal $=25{,}464(8760)(0.75)=167{,}300$ tonnes/yr (at 0.75 CF-equivalent hours).

---

*Total: 20 problems, roughly 100 individual itemized unknowns. C1–C3 are Rankine variants; C4–C10 steam-plant components; C11–C14 variable load; C15–C18 diesel; C19–C20 cross-lesson. Every value independently computed. Where a problem admits two defensible modeling assumptions (e.g., C16 altitude derating), both are shown — state which you used.*
