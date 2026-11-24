---
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
type: note
---

# ME 414 — Easy Computational Drills (Lessons 1–4)

> [!info] What this is
> 120 single-step computational drills, one question and one answer each, built to drill the *formulas* into memory through repetition. Each item plugs numbers straight into one equation from the reading packs. No situational reasoning — that is what the medium set is for. Work a block, then check against the answer key at the end of that lesson's section. Round as shown; small differences from rounding are fine.
>
> Reference constants: $g=9.81$, air $R=0.287$ kJ/kg·K, $c_p=1.005$, $c_v=0.718$, $k=1.4$; water $c_{pw}=4.187$ kJ/kg·°C; latent heat at 100 °C $=2257$ kJ/kg; 1 BoHP $=35{,}322$ kJ/hr; 1 hp $=0.746$ kW; 8760 hr/yr; sea-level 29.92 inHg / 520 °R.

---

## Lesson 1 — Rankine cycle and thermodynamics (25 items)

Formulas in play: $\eta_{Carnot}=1-T_L/T_H$; $w_T=h_1-h_2$; $w_P=v(P_2-P_1)$; $q_A=h_1-h_4$; $q_R=h_2-h_3$; $w_{net}=w_T-w_P$; $\eta_{th}=w_{net}/q_A$; $BWR=w_P/w_T$; $SSC=3600/w_{net}$; $HR=3600/\eta_{th}$; $x=(s-s_f)/s_{fg}$; $h=h_f+x\,h_{fg}$; $\eta_{II}=\eta_{th}/\eta_{Carnot}$; $\dot W=\dot m\,w$; reheat $q_A=(h_1-h_6)+(h_3-h_2)$; $y=(h_7-h_6)/(h_2-h_6)$; $c_p-c_v=R$; $k=c_p/c_v$.

1. Carnot efficiency between $T_H=800$ K and $T_L=300$ K.
2. Carnot efficiency between $T_H=850$ K and $T_L=310$ K.
3. Carnot efficiency between $T_H=750$ K and $T_L=295$ K.
4. Turbine work if $h_1=3350$, $h_2=2100$ kJ/kg.
5. Turbine work if $h_1=3400$, $h_2=2250$ kJ/kg.
6. Pump work, $v=0.001$ m³/kg, $P_2=8000$ kPa, $P_1=10$ kPa.
7. Pump work, $v=0.001017$ m³/kg, $P_2=5000$ kPa, $P_1=10$ kPa.
8. Heat added, $h_1=3450$, $h_4=190$ kJ/kg.
9. Heat rejected, $h_2=2200$, $h_3=180$ kJ/kg.
10. Net work if $w_T=(3400-2200)$ and $w_P=(200-180)$ kJ/kg.
11. Thermal efficiency if $w_T=1200$, $w_P=20$, $q_A=(3400-200)$ kJ/kg.
12. Back work ratio if $w_P=15$, $w_T=1200$ kJ/kg.
13. Specific steam consumption if $w_{net}=1180$ kJ/kg.
14. Heat rate if $\eta_{th}=0.38$.
15. Exhaust quality at 10 kPa, $s=6.5$, $s_f=0.6493$, $s_{fg}=7.5009$ kJ/kg·K.
16. Enthalpy of wet steam, $h_f=191.8$, $x=0.78$, $h_{fg}=2392.8$ kJ/kg.
17. Second-law efficiency, $\eta_{th}=0.38$, $T_H=811$ K, $T_L=300$ K.
18. Net power, $\dot m=50$ kg/s, $w_{net}=1180$ kJ/kg (answer in MW).
19. Heat input rate, $\dot m=20$ kg/s, $q_A=1200$ kJ/kg (answer in kW).
20. Reheat heat added: $h_1=3450$, $h_6=720$, $h_3=3480$, $h_2=2900$ kJ/kg.
21. Reheat turbine work: $h_1=3450$, $h_2=2900$, $h_3=3480$, $h_4=2300$ kJ/kg.
22. Work ratio if $BWR=0.0125$.
23. OFWH extraction fraction, $h_7=762$, $h_6=192$, $h_2=2600$ kJ/kg.
24. Gas constant $R$ if $c_p=1.005$, $c_v=0.718$ kJ/kg·K.
25. Specific heat ratio $k$ if $c_p=1.005$, $c_v=0.718$.

> [!success]- Answer key — Lesson 1
> 1. 62.5% — 2. 63.53% — 3. 60.67% — 4. 1250 kJ/kg — 5. 1150 kJ/kg — 6. 7.99 kJ/kg — 7. 5.075 kJ/kg — 8. 3260 kJ/kg — 9. 2020 kJ/kg — 10. 1180 kJ/kg — 11. 36.88% — 12. 1.25% — 13. 3.051 kg/kWh — 14. 9473.7 kJ/kWh — 15. 0.78 — 16. 2058.2 kJ/kg — 17. 60.31% — 18. 59.0 MW — 19. 24,000 kW — 20. 3310 kJ/kg — 21. 1730 kJ/kg — 22. 0.9875 — 23. 0.2367 — 24. 0.287 kJ/kg·K — 25. 1.4

---

## Lesson 2 — Steam power plant components (32 items)

Formulas in play: $Q_A=m_fQ_h$; $FE=(h_s-h_f)/2257$; Equiv. Evap. $=\dot m_s\,FE$; Developed BoHP $=\dot m_s(h_s-h_f)/35{,}322$; Rated BoHP $=HS/0.91$ (water) or $HS/1.1$ (fire); %Rating; $\eta_{BO}=\dot m_s(h_s-h_f)/(\dot m_fQ_h)$; nozzle $V_2=44.72\sqrt{\Delta h}$ or $\sqrt{2000\,\Delta h+V_1^2}$; $\eta_n$; $\dot m=AV/v$; $V_D=\pi D^2LN/2$; $P_{ind}=P_{mi}V_D$; $P_b=2\pi TN/60$; $P_f=P_{ind}-P_b$; $e_m=P_b/P_{ind}$; condenser $M_wc_{pw}\Delta t=m_s(h_s-h_f)$; $e_v=(P_{atm}-P_{tot})/(P_{atm}-P_{sat})$; $W_p=mv_1(P_2-P_1)$; $Z_w=353H(1/T_a-1/T_g)$; $\rho=P/RT$; Willan $m_s=mx+b$.

1. Heat supplied, $m_f=1500$ kg/hr, $Q_h=25{,}000$ kJ/kg.
2. Factor of evaporation, $h_s=2760$, $h_f=100.6$ kJ/kg.
3. Factor of evaporation, $h_s=2748$, $h_f=419$ kJ/kg.
4. Equivalent evaporation, $\dot m_s=7000$ kg/hr, $FE=1.178$.
5. Developed BoHP, $\dot m_s=6000$ kg/hr, $h_s-h_f=2650$ kJ/kg.
6. Rated BoHP (water-tube), $HS=185$ m².
7. Rated BoHP (fire-tube), $HS=150$ m².
8. Percent rating, developed $=450$ hp, rated $=203.3$ hp.
9. Boiler efficiency, $\dot m_s=7000$, $h_s-h_f=2650$, $m_f=1360$ kg/hr, $Q_h=20{,}934$ kJ/kg.
10. ASME evaporation units, $\dot m_s=6500$ kg/hr, $h_s-h_f=2600$ kJ/kg.
11. Boiler economy, $\dot m_s=7260$, $\dot m_f=1360$ kg/hr.
12. Nozzle exit velocity (shortcut), $\Delta h=180$ kJ/kg.
13. Nozzle exit velocity (shortcut), $\Delta h=250$ kJ/kg.
14. Nozzle exit velocity (full), $\Delta h=200$ kJ/kg, $V_1=50$ m/s.
15. Nozzle efficiency, actual $\Delta h=230$, isentropic $\Delta h=280$ kJ/kg.
16. Mass flow, $A=0.002$ m², $V=400$ m/s, $v=0.15$ m³/kg.
17. Steam-engine displacement, $D=0.3$ m, $L=0.4$ m, $N=5$ rev/s (rod neglected).
18. Indicated power, $P_{mi}=500$ kPa, $V_D=0.85$ m³/s.
19. Brake power, $T=5$ kN·m, $N=300$ rpm.
20. Friction power, $P_{ind}=850$, $P_b=780$ kW.
21. Mechanical efficiency, $P_b=780$, $P_{ind}=850$ kW.
22. Condenser heat rejected, $M_w=200$ kg/s, $c_{pw}=4.187$, $\Delta t=8$ °C.
23. Vacuum efficiency (corrected), $P_{atm}=760$, $P_{tot}=90$, $P_{sat}=75$ mmHg.
24. Feed-pump work, $m=50$ kg/s, $v_1=0.001$, $P_2=6000$, $P_1=100$ kPa.
25. Theoretical natural draft, $H=30$ m, $T_a=300$ K, $T_g=560$ K.
26. Density of air, $P=101.325$ kPa, $R=0.287$, $T=300$ K.
27. Ideal turbine work, $\dot m_s=10$ kg/s, $h_1=3400$, $h_2=2300$ kJ/kg.
28. Generator efficiency, generator out $=9500$, turbine out $=10{,}000$ kW.
29. Willan steam rate, slope $m=12$, load $x=5000$ kW, $b=800$ kg/hr.
30. Factor of evaporation, $h_s=2700$, $h_f=500$ kJ/kg.
31. Rated BoHP (water-tube), $HS=250$ m².
32. Heat supplied, $m_f=2000$ kg/hr, $Q_h=30{,}000$ kJ/kg.

> [!success]- Answer key — Lesson 2
> 1. 37,500,000 kJ/hr — 2. 1.1783 — 3. 1.0319 — 4. 8246 kg/hr — 5. 450.14 hp — 6. 203.30 hp — 7. 136.36 hp — 8. 221.35% — 9. 65.16% — 10. 16,900,000 kJ/hr — 11. 5.338 kg steam/kg fuel — 12. 600.0 m/s — 13. 707.1 m/s — 14. 634.4 m/s — 15. 82.14% — 16. 5.333 kg/s — 17. 0.2827 m³/s — 18. 425.0 kW — 19. 157.08 kW — 20. 70 kW — 21. 91.76% — 22. 6699.2 kW — 23. 97.81% — 24. 295.0 kW — 25. 16.389 mm water — 26. 1.1768 kg/m³ — 27. 11,000 kW — 28. 95.0% — 29. 60,800 kg/hr — 30. 0.9747 — 31. 274.73 hp — 32. 60,000,000 kJ/hr

---

## Lesson 3 — Variable load (30 items)

Formulas in play: $DF=\text{MaxDem}/\text{Connected}$; $\text{Avg}=\text{kWh}/\text{hr}$; $LF=\text{Avg}/\text{Peak}$; Div.F $=\sum\text{indiv max}/\text{coincident}$; $PCF=\text{actual}/\text{max possible}$; $UF=\text{kWh}/(\text{cap}\times\text{hrs run})$; Util.F $=\text{MaxDem}/\text{Rated}$; Op.F $=\text{service hrs}/\text{period hrs}$; Reserve $=\text{Cap}-\text{Peak}$; coincident $=\text{sum}/\text{Div.F}$; connected $=\text{MaxDem}/DF$.

1. Average load, max demand $100$ MW, load factor $40\%$.
2. Annual energy, average load $40{,}000$ kW (answer in million kWh).
3. Demand factor, max demand $20$ MW, connected $43$ MW.
4. Average load, $61.5\times10^6$ kWh/yr (answer in MW).
5. Load factor, average $7020.5$ kW, peak $20{,}000$ kW.
6. Daily energy: $100$ MW for 2 h + $50$ MW for 6 h.
7. Annual energy, $500$ MWh/day for $320$ days.
8. Annual load factor, $160{,}000$ MWh, peak $100$ MW.
9. Average load, max demand $15{,}000$ kW, load factor $50\%$.
10. Plant capacity, average $7500$ kW, capacity factor $40\%$.
11. Reserve capacity, plant capacity $18{,}750$ kW, peak $15{,}000$ kW.
12. Hours operated, use factor $48.5\%$, capacity factor $42.4\%$.
13. Station max demand, regional peaks sum $30$ MW, diversity $1.5$.
14. Annual energy, max demand $20$ MW, load factor $60\%$ (answer in GWh).
15. Coincident domestic demand, group max $1500$ kW, group diversity $1.2$.
16. Coincident commercial demand, group max $2000$ kW, group diversity $1.1$.
17. Connected load (domestic), max demand $1500$ kW, demand factor $0.8$.
18. Connected load (industrial), max demand $10{,}000$ kW, demand factor $1.0$.
19. Demand factor, max demand $600$ kW, connected $1000$ kW.
20. Average load, $4800$ kWh over 24 h.
21. Load factor, average $200$ kW, peak $500$ kW.
22. Diversity factor, individual maxima $5+8+6+4$ MW, coincident $15$ MW.
23. Plant capacity factor, $3\times10^6$ kWh/yr, capacity $1$ MW.
24. Utilization factor, max demand $18$ MW, rated $25$ MW.
25. Reserve over peak, capacity $25$ MW, peak $18$ MW.
26. Max demand, connected $5000$ kW, demand factor $0.65$.
27. Annual energy, average $12{,}000$ kW (answer in million kWh).
28. Station peak, regional peaks $25+15+20$ MW, diversity $1.4$.
29. Use factor, $5\times10^6$ kWh, capacity $2$ MW, $3000$ hrs run.
30. Operation factor, $6000$ service hrs in 8760.

> [!success]- Answer key — Lesson 3
> 1. 40.0 MW — 2. 350.4 million kWh — 3. 0.4651 — 4. 7.021 MW — 5. 0.351 — 6. 500 MWh/day — 7. 160,000 MWh/yr — 8. 18.26% — 9. 7500 kW — 10. 18,750 kW — 11. 3750 kW — 12. 7658 hr — 13. 20.0 MW — 14. 105.1 GWh — 15. 1250.0 kW — 16. 1818.2 kW — 17. 1875.0 kW — 18. 10,000 kW — 19. 0.60 — 20. 200.0 kW — 21. 0.40 — 22. 1.5333 — 23. 34.25% — 24. 72.0% — 25. 7 MW — 26. 3250 kW — 27. 105.12 million kWh — 28. 42.86 MW — 29. 83.33% — 30. 68.49%

---

## Lesson 4 — Diesel power plant (35 items)

Formulas in play: $E_c=m_fQ_h$; $°API=141.5/SG-131.5$; $Q_h^{ASME}=41{,}130+139.6(°API)$; $Q_h^{BoS}=51{,}716+8793.8(SG)^2$; $NCV=GCV-Q_L$, $Q_L=2442.3\cdot9(0.26-0.15\,SG)$; $A/F=m_a/m_f$; $m_a=PV/RT$; $V_D=\frac{\pi}{4}D^2LNc$ (2-stroke) or $\frac{\pi}{4}D^2L\frac{N}{2}c$ (4-stroke); $PS=2LN$; $IP=IMEP\cdot V_D$; $BP=BMEP\cdot V_D=2\pi TN=\frac{2\pi TN}{33{,}000}$ (hp); $FP=IP-BP$; $e_m=BP/IP$; $e_g=EP/BP$; $e_{ti}=IP/(m_fQ_h)$; $e_{tb}=BP/(m_fQ_h)$; $SFC=m_f\cdot3600/\text{power}$; $HR=m_f\cdot3600\,Q_h/\text{power}$; $N=120f/P$; $m_g=m_a+m_f$; cooling $=m_wc_p\Delta t$; altitude $B=29.92-h/1000$, $T=520-3.6h/1000$, $P_e=P_s(B/29.92)\sqrt{T/520}$.

1. Fuel energy rate, $m_f=50$ kg/hr, $Q_h=44{,}000$ kJ/kg (answer in MJ/hr).
2. API gravity, $SG=0.85$.
3. API gravity, $SG=0.905$.
4. Higher heating value (ASME), $°API=35$.
5. Higher heating value (Bureau of Std), $SG=0.86$.
6. Net calorific value, $GCV=45{,}000$ kJ/kg, $SG=0.86$.
7. Latent-heat loss $Q_L$, $SG=0.85$.
8. Air-fuel ratio, $m_a=90$, $m_f=6$ kg/min.
9. Intake air mass, $P=101.325$ kPa, $V=2$ m³, $R=0.287$, $T=300$ K.
10. Displacement (2-stroke), $D=0.1$ m, $L=0.12$ m, $N=33.33$ rev/s, $c=6$.
11. Displacement (4-stroke), same data as `#10`.
12. Piston speed, $L=0.12$ m, $N=2000$ rpm.
13. Indicated power, $IMEP=700$ kPa, $V_D=0.28$ m³/s.
14. Brake power, $BMEP=600$ kPa, $V_D=0.28$ m³/s.
15. Brake power, $T=0.712$ kN·m, $N=33.33$ rev/s.
16. Brake power (hp), $T=500$ ft·lb, $N=1500$ rpm.
17. Friction power, $IHP=240$, $BHP=200$ hp.
18. Mechanical efficiency, $BP=200$, $IP=240$ hp.
19. Generator efficiency, $EP=920$, $BP=1000$ kW.
20. Indicated thermal efficiency, $IP=179$ kW, $m_f=30.68$ kg/hr, $Q_h=44{,}600$ kJ/kg.
21. Brake thermal efficiency, $BP=114.88$ kW, $m_f=30.68$ kg/hr, $Q_h=44{,}600$ kJ/kg.
22. Brake SFC, $m_f=360$ kg/hr, $BP=746$ kW.
23. Indicated SFC, $m_f=100$ kg/hr, $IP=179.04$ kW.
24. Engine heat rate, $m_f=30.68$ kg/hr, $Q_h=44{,}600$ kJ/kg, $BP=114.88$ kW.
25. Generator speed, $f=60$ Hz, $P=30$ poles.
26. Generator speed, $f=60$ Hz, $P=4$ poles.
27. Exhaust gas mass rate, $m_a=90$, $m_f=6$ kg/min.
28. Cooling loss, $m_w=3$ kg/s, $c_p=4.187$, $\Delta t=15$ °C.
29. Barometric pressure at $6500$ ft, $B=29.92-h/1000$.
30. Absolute temperature at $6500$ ft, $T=520-3.6h/1000$.
31. Combined altitude derate factor at $B=23.42$ inHg, $T=496.6$ °R.
32. Derated power, sea-level $2.5$ MW, factor from `#31`.
33. Waste-heat available, $m_g=10$ kg/s, $c_{pg}=1.0$, gas $950\to250$ °C.
34. Steam raised, $Q=7000$ kW, $h_s=2794.3$, $h_f=397.96$ kJ/kg.
35. Density ratio (derate), site $93$ kPa/296 K vs. rated $101.3$ kPa/300 K.

> [!success]- Answer key — Lesson 4
> 1. 2200 MJ/hr — 2. 34.97 — 3. 24.85 — 4. 46,016 kJ/kg — 5. 58,220 kJ/kg — 6. 42,121 kJ/kg — 7. 2912.4 kJ/kg — 8. 15.0 — 9. 2.354 kg — 10. 0.1885 m³/s — 11. 0.0942 m³/s — 12. 8.0 m/s — 13. 196.0 kW — 14. 168.0 kW — 15. 149.11 kW — 16. 142.8 hp — 17. 40 hp — 18. 83.33% — 19. 92.0% — 20. 47.09% — 21. 30.22% — 22. 0.4826 kg/kWh — 23. 0.5585 kg/kWh — 24. 11,911 kJ/kWh — 25. 240 rpm — 26. 1800 rpm — 27. 96 kg/min — 28. 188.41 kW — 29. 23.42 inHg — 30. 496.6 °R — 31. 0.7649 — 32. 1.912 MW — 33. 7000 kW — 34. 2.921 kg/s — 35. 0.9305

---

*Total: 122 items (25 + 32 + 30 + 35). Every answer independently computed. Re-drill any block you miss more than two on before moving to the medium set.*
