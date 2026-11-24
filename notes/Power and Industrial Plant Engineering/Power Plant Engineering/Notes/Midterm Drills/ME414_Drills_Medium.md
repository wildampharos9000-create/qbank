---
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
type: note
---

# ME 414 — Medium Situational Drills (Lessons 1–4)

> [!info] What this is
> 50 worded, situational problems, one question and one answer each. Unlike the easy set, these do not name the formula — you have to read the situation, decide which two or three equations connect, and chain them. This is the tier that builds the logic of *how the formulas interlock*. Each answer is the single value asked for (a few carry a labelled intermediate so you can check where a chain went wrong). Steam properties use IAPWS-IF97; round reasonably.
>
> **The givens are described, not labelled.** A number is handed to you by what it physically is — "the steam as it enters the turbine," "the load at the busiest instant of the year," "everything wired to the feeder" — and identifying which symbol it belongs to is the first half of the work. Where an enthalpy is quoted, decide its state index before you use it; where a ratio is quoted, decide which two quantities it divides. Misreading a given produces a clean-looking wrong answer, which is the failure this tier is built to expose.
>
> Constants as in the easy set: air $R=0.287$, $c_p=1.005$, $c_v=0.718$, $k=1.4$; water $c_{pw}=4.187$; latent heat at 100 °C $=2257$ kJ/kg; 1 BoHP $=35{,}322$ kJ/hr; 1 hp $=0.746$ kW; 8760 hr/yr.

---

## Lesson 1 — Rankine cycle (12 items)

1. A simple Rankine cycle works between a boiler at 8 MPa and a condenser at 10 kPa. Three enthalpies are known: the steam arriving at the turbine, 3373.7 kJ/kg; the steam as it would leave a frictionless expansion to the condenser pressure, 2192.0 kJ/kg; and the liquid drawn off the condenser, 191.83 kJ/kg, occupying 0.001010 m³/kg. Find the thermal efficiency, charging the cycle for the work its pump consumes.
2. For the same cycle in `#1`, find the mass of steam the plant must circulate for each kilowatt-hour it delivers.
3. A cycle converts 36.12% of the heat it receives into net work. The hottest and coldest temperatures it works between are 818 K and 300 K. Find how close it comes to the best any cycle could do between those two temperatures.
4. Steam arrives at a turbine carrying 3400 kJ/kg. A loss-free expansion to the same back pressure would leave it holding 2250 kJ/kg, but the real machine recovers only 85% of that drop. Find the enthalpy the steam actually carries out.
5. A cycle expands steam from the boiler at 3399 kJ/kg down to 2900 kJ/kg, returns it to the boiler where it is brought back up to 3457 kJ/kg, then expands it again to 2500 kJ/kg before the condenser, which discharges liquid at 191.8 kJ/kg occupying 0.00101 m³/kg. The boiler runs at 8 MPa. Find the thermal efficiency.
6. In a cycle with one direct-contact heater, steam tapped off the turbine arrives at the heater carrying 2600 kJ/kg and meets feedwater carrying 192 kJ/kg. The mixture leaves the heater as saturated liquid at 762 kJ/kg. Find what fraction of the boiler's steam had to be tapped off.
7. A plant is required to put 100 MW out to the grid. Each kilogram of steam completes its circuit having yielded a net 1160 kJ. Find the steam flow the plant must sustain.
8. A cycle circulates 85 kg/s of steam and takes 3200 kJ into each kilogram at the boiler. The boiler passes on 88% of the energy released by its coal, which holds 25,000 kJ/kg. Find the rate at which coal must be fed, in kg/hr.
9. Steam expands with no friction and no heat loss down to 10 kPa, having entered the turbine with an entropy of 6.8 kJ/kg·K. At 10 kPa the saturated liquid carries 0.6493 kJ/kg·K and 191.83 kJ/kg, and the change from liquid to vapour adds 7.5009 kJ/kg·K and 2392.8 kJ/kg. Find the enthalpy at exhaust.
10. Feedwater occupying 0.001073 m³/kg is raised from the condenser pressure of 10 kPa to a boiler pressure of 15 MPa. Estimate the work the pump must put into each kilogram, treating the liquid as incompressible.
11. A cycle turns 40% of its heat input into net work. Find the heat it must be supplied for every kilowatt-hour it delivers.
12. A real cycle converts 37% of its heat into work while working between 810 K and 305 K. Find, as a decimal fraction, the margin by which it falls short of what is thermodynamically possible between those temperatures.

> [!success]- Answer key — Lesson 1
> 1. 36.98% — 2. 3.067 kg/kWh — 3. 57.04% — 4. $h_{2a}=2422.5$ kJ/kg (actual work 977.5 kJ/kg) — 5. 38.55% — 6. 0.2367 — 7. 86.21 kg/s — 8. 44,509 kg/hr (12.36 kg/s) — 9. $x=0.82$, $h_2=2153.9$ kJ/kg — 10. 16.08 kJ/kg — 11. 9000 kJ/kWh — 12. 0.2535 (25.35 percentage points below Carnot)

---

## Lesson 2 — Steam plant components (13 items)

13. A boiler turns out 7260 kg/hr of steam carrying 2769 kJ/kg, drawing its water in at 100.6 kJ/kg. Find the figure that rescales its output to a common 100 °C basis, and the mass of water that basis corresponds to.
14. The boiler in `#13` presents 185 m² of surface to its gases, with water inside the tubes. Find the horsepower it is actually developing and how that compares with the horsepower its surface entitles it to be called.
15. The boiler in `#13` is fed 1360 kg/hr of coal which releases 20,934 kJ for every kilogram burned. Find the fraction of that release which reaches the steam.
16. Steam passes through a nozzle, arriving with negligible speed and giving up 210 kJ/kg on the way through. It flows at 2.0 kg/s and leaves occupying 0.12 m³/kg. Find the speed at exit and the opening it must pass through, in cm².
17. A double-acting engine of 0.35 m bore and 0.45 m stroke turns 4 times a second, the indicator diagram averaging 520 kPa over the stroke (neglect the rod). A brake applied to the shaft reads 6 kN·m while it turns at 240 rpm. Find the power developed in the cylinder, the power reaching the shaft, the difference between them, and their ratio.
18. A surface condenser takes 6 kg/s of exhaust steam carrying 2500 kJ/kg and discharges it as liquid at 180 kJ/kg. The water sent through its tubes leaves 9 °C warmer than it entered. Find how much of that water is required per second.
19. A condenser sits at 95 mmHg absolute while the steam exhausting into it has a saturation pressure of 70 mmHg at its own temperature. The barometer reads 760 mmHg. Find how close the condenser comes to the deepest vacuum its exhaust temperature permits.
20. Gas leaves a 35 m stack at 580 K into air at 303 K. Find the draft the stack produces unaided, in mm of water.
21. A turbine passes 12 kg/s of steam through an available drop of 1050 kJ/kg, converting 87% of that drop into shaft work, and drives a machine that converts 95% of the shaft work into electricity. Find the power at the shaft and the power at the terminals.
22. An engine governed purely by throttling consumes 3000 kg/hr of steam while producing 1000 kW, and 8000 kg/hr while producing 5000 kW. Find the rate at which its consumption grows with output, and what it would consume at 3000 kW.
23. Steam enters a turbine at 3400 kJ/kg and leaves at 2300 kJ/kg; the water returned to the boiler carries 420 kJ/kg. The turbine converts 87% of the available drop, and the generator on its shaft converts 95% of what reaches it. Find the fraction of the energy charged to the steam that reaches the terminals.
24. A boiler raises 5.2 kg of steam for every kilogram of fuel burned, and its output rescaled to the 100 °C basis is 1.15 times its raw output per kilogram. Find its evaporation per kilogram of fuel on that common basis.
25. A pump moves 45 kg/s of water occupying 0.00108 m³/kg from 15 kPa up to 7 MPa, and 75% of the shaft work it is given reaches the water. Find the work delivered to the water and the power that must be supplied to the pump.

> [!success]- Answer key — Lesson 2
> 13. $FE=1.1823$; EE $=8583.3$ kg/hr — 14. Developed 548.46 hp; 269.78% rating — 15. 68.05% — 16. $V_2=648.1$ m/s; area $3.703$ cm² — 17. $P_{ind}=180.11$ kW, $P_b=150.80$ kW, $P_f=29.31$ kW, $e_m=83.73\%$ — 18. 369.4 kg/s — 19. 96.38% — 20. 19.474 mm water — 21. Turbine 10,962 kW; generator 10,413.9 kW — 22. slope 1.25 kg/hr per kW; 5500 kg/hr at 3000 kW — 23. 30.51% — 24. 5.98 kg/kg — 25. $W_p=339.47$ kW; input 452.63 kW

---

## Lesson 3 — Variable load (12 items)

26. Everything wired to a feeder adds up to 8000 kW of continuous rating, but at the busiest instant only 60% of that is drawing power. Over the year the feeder carries, on average, 45% of what it carried at that busiest instant. Find the load at the busiest instant and the energy delivered over the year, in million kWh.
27. Two stations, one never exceeding 12 MW and the other never exceeding 8 MW, are tied together; their two busiest instants do not coincide, and the sum of their separate peaks overshoots the tied system's peak by a factor of 1.25. The units installed across both total 25 MW. Find the tied system's peak and the margin above it.
28. A plant whose installed units total 20 MW delivered, over a year, 55% of the energy it would have produced running flat out for all 8760 hours. Counting only the hours it was actually turning, it delivered 68% of what it could have produced in those hours. Find how long it ran and the energy it generated, in million kWh.
29. Through one day a station carries 20 MW for 8 hours, 40 MW for 10 hours, and 10 MW for the remaining 6. Find the day's energy, the level it would have held if that energy were spread evenly, and the ratio of that level to the highest it actually reached.
30. Three groups of customers have continuous ratings of 2000 kW, 3000 kW and 5000 kW, of which 70%, 60% and 90% respectively are drawing power when each group is at its own busiest. The three groups do not peak together, and the sum of their separate peaks overshoots the station's peak by a factor of 1.3. Find the sum of the three groups' own peaks and the station's peak.
31. A station never exceeded 80 MW at any instant during the year. Whenever it was running it held 45 MW on average, but it stood out of service for 30 days of overhaul. Find the energy it generated in GWh, and the ratio of its year-round average to that 80 MW figure.
32. A plant faces a load that never exceeds 25,000 kW. Its year-round average is 60% of that figure, and that same average is 45% of what its installed units could sustain. Find how much installed capacity sits above the worst instant the plant sees.
33. Two stations each face a load that never exceeds 50 MW. One holds 40% of that on average through the year, the other 70%. Find how much more energy, in GWh, the steadier one delivers.
34. A plant whose installed units total 15 MW was turning for 4000 hours of the year and put out 45 million kWh. Find the fraction of what it could have produced *in those hours* that it actually produced.
35. Added separately, the busiest instants of the individual consumers on a system come to 40 MW, yet the station itself never sees more than 28 MW at once. Find the factor by which the separate peaks overshoot the combined one.
36. A year's load readings, sorted from largest to smallest, approximate to three steps: 30 MW held for 2000 hours, 20 MW for 3000 hours, and 10 MW for the remaining 3760. Find the year's energy in MWh.
37. A plant whose installed units total 100 MW generated $5.256\times10^8$ kWh over the year. Find the fraction of the year's theoretical maximum output that represents.

> [!success]- Answer key — Lesson 3
> 26. Max demand 4800 kW; 18.922 million kWh — 27. Combined peak 16.0 MW; reserve 9.0 MW — 28. 7085 hr; 96.36 million kWh — 29. 620 MWh/day; 25.833 MW avg; 64.58% LF — 30. Sum 7700 kW; station max demand 5923.1 kW — 31. 361.8 GWh; 51.63% annual LF — 32. 8333 kW — 33. 131.4 GWh — 34. 75.0% — 35. 1.4286 — 36. 157,600 MWh — 37. 60.0%

---

## Lesson 4 — Diesel power plant (13 items)

38. A diesel fuel weighs 0.88 times as much as water at the reference temperature and is burned at 45 kg/hr. Find the gravity figure the petroleum industry quotes for it, the heating value the ASME correlation returns from that figure, and the rate at which chemical energy enters the engine, in MJ/hr.
39. A six-cylinder engine of 0.25 m bore and 0.30 m stroke fires once every two revolutions and turns at 8.33 rev/s, its indicator diagram averaging 650 kPa. Of what the cylinders develop, 82% reaches the shaft, and 90% of that reaches the terminals. Find the volume swept per second, the power developed in the cylinders, the power at the shaft, and the power at the terminals.
40. A brake applied to the engine of `#39` reads 8.5 kN·m while it turns at 300 rpm. Find the power that represents and the average cylinder pressure that would have produced it directly.
41. An engine puts 250 kW out at its shaft while consuming 62 kg/hr of fuel that releases 43,000 kJ/kg. Find the fraction of the fuel's energy reaching the shaft and the fuel required per shaft kilowatt-hour.
42. An engine gives up 180 kW to friction on the way from cylinder to shaft, where 1000 kW is delivered. Find the power the cylinders developed and the fraction of it that survived.
43. An engine draws in, each intake, 3.5 m³ of air at 100 kPa and 310 K, and burns one kilogram of fuel for every 20 kilograms of that air. Find the mass of air taken in and the fuel burned with it.
44. An engine rated 1.8 MW at sea level is installed 5000 ft up. Allowing for both the thinner air and the cooler air, find the power it can now be expected to make.
45. Exhaust gas flows at 8 kg/s, holding 1.05 kJ per kilogram per degree, and is cooled from 880 °C to 300 °C by a boiler which raises water from 420 kJ/kg to steam at 2758 kJ/kg. Find the heat handed over and the steam raised, in kg/hr.
46. An alternator with 12 poles is tied to a 60 Hz grid. Find the speed it must turn at.
47. A fuel weighs 0.82 times as much as water and releases 45,500 kJ/kg when its combustion water is condensed out. Find the energy carried away when that water instead leaves as vapour, and the heating value that leaves.
48. An engine burns 70 kg/hr of fuel releasing 43,000 kJ/kg and delivers 340 kW at its shaft. Find the fuel energy charged per shaft kilowatt-hour, and check the efficiency it implies.
49. A four-cylinder engine of 0.2 m bore and 0.25 m stroke fires once every two revolutions and turns at 1200 rpm. Find the speed of the piston along the bore and the volume swept per second.
50. An engine burns 120 kg/hr of fuel releasing 43,000 kJ/kg. The water circulating through its jackets flows at 8 kg/s and leaves 12 °C warmer than it entered. Find the energy entering as fuel, the energy leaving in the jacket water, and the second as a percentage of the first.

> [!success]- Answer key — Lesson 4
> 38. API 29.30; $Q_h=45{,}220$ kJ/kg; $E_c=2034.9$ MJ/hr — 39. $V_D=0.368$ m³/s; IP 239.21 kW; BP 196.15 kW; EP 176.53 kW — 40. BP 267.04 kW; BMEP 725.6 kPa — 41. $e_{tb}=33.76\%$; BSFC 0.248 kg/kWh — 42. IP 1180 kW; $e_m=84.75\%$ — 43. 3.934 kg air; 0.1967 kg fuel — 44. 1.473 MW — 45. 4872 kW; 7502 kg/hr (2.084 kg/s) — 46. 600 rpm — 47. $Q_L=3011.4$ kJ/kg; NCV 42,489 kJ/kg — 48. 8853 kJ/kWh; ≈40.66% — 49. PS 10.0 m/s; $V_D=0.3142$ m³/s — 50. Fuel 1433.3 kW; cooling 402.0 kW; 28.04%

---

*Total: 50 items (12 + 13 + 12 + 13). Each requires reading the situation and chaining formulas. If a chain breaks, the labelled intermediates in the key show which link failed.*
