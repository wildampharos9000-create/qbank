---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Compressed air & gas compressors"
drill: ipe-plant-air
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - compressed-air
  - reviewer
---

# Compressed Air and Industrial Gas Systems - Reviewer

> [!abstract] What this lesson asks for
> - Plant air train order (wet side vs. dry side), demand estimation (load factor, simultaneity, leaks, expansion), and site FAD conversion.
> - Capacity control, air receiver functions, mandatory safety fittings, storage sizing, pump-up time, and ASME VIII UG-27 wall thickness.
> - Aftercooler condensation (Dalton's law), dryer PDP limits, filter staging, and ISO 8573-1 purity classes.
> - Ring-main piping, 1:100 slope, goosenecks, drip legs, PSME vs. ANSI/ASME A13.1 color codes, industrial gas bans, ultrasonic leaks, and intake cooling savings.

Full treatment, derivations and every worked step: [[Compressed Air and Industrial Gas Systems]].

## 1. Terms

- **Plant air train:** Wet side (intake filter/silencer, compressor, aftercooler, moisture separator, wet receiver) followed by dry side (particulate/coalescing filters, dryer, optional dry receiver, header, point-of-use FRL).
- **Free Air Delivered (FAD):** Actual compressed-air volume flow restated at ambient intake pressure and temperature.
- **Load factor ($LF$) and simultaneity ($u_{\text{sim}}$):** $LF$ is the cycle fraction a tool draws air; $u_{\text{sim}} \le 1.0$ is the fraction of load-factored tools running together at peak load.
- **Unloader:** Control device that relieves startup cylinder pressure and holds suction valves open (reciprocating) or closes the inlet butterfly and blows down the sump (screw) at $P_{\max}$ so the unit idles without stopping the motor.
- **Capacity control:** **Start/Stop** ($0\%$ idle power, $\le 6\text{ to }10$ starts/h, $< 15\text{ kW}$); **Load/Unload** ($25\text{ to }35\%$ power at zero air); **Inlet Modulation** ($\sim 70\%$ power at zero flow); **VFD** (power tracks demand linearly down to $20\text{ to }25\%$ speed).
- **Air receiver:** Cylindrical steel vessel downstream of the aftercooler that damps pulsations, buffers surges, settles water/oil, and stabilizes control feedback. Mandatory fittings: **safety relief valve** at or below MAWP (no shutoff valve between tank and relief) and **bottom drain valve**.
- **Aftercooler:** Discharge heat exchanger cooling hot air ($150\text{ to }180\ ^\circ\text{C}$) to $30\text{ to }40\ ^\circ\text{C}$ to condense bulk moisture before piping.
- **Pressure Dew Point (PDP):** Temperature at operating pressure where water vapor condenses. Atmospheric dew point is always lower than PDP.
- **Air dryers:** **Refrigerated** ($+2\text{ to }+3\ ^\circ\text{C}$ PDP, freeze floor $0\ ^\circ\text{C}$); **Desiccant** ($-40\ ^\circ\text{C}$ alumina/silica gel, $-70\ ^\circ\text{C}$ molecular sieve; physical **adsorption**; heatless purges $\sim 15\%$ air); **Membrane** ($-20\text{ to }-40\ ^\circ\text{C}$, $15\text{ to }20\%$ purge, no power); **Deliquescent** (salt tablets dissolve by **absorption**, $10\text{ to }15\ ^\circ\text{C}$ below inlet $T$).
- **ISO 8573-1:2010 `[Solid : Water : Oil]`:** Water PDP: Class 1 ($-70\ ^\circ\text{C}$), Class 2 ($-40\ ^\circ\text{C}$), Class 3 ($-20\ ^\circ\text{C}$), Class 4 ($+3\ ^\circ\text{C}$). Oil ($\text{mg/m}^3$): Class 1 ($\le 0.01$, needs activated carbon), Class 2 ($\le 0.1$), Class 3 ($\le 1.0$), Class 4 ($\le 5.0$). Filter staging: particulate ($1\text{ to }5\ \mu\text{m}$), coalescing ($0.01\ \mu\text{m}$ aerosols), activated carbon (oil vapor).
- **Ring-main header:** Closed loop feeding takeoffs from two directions, cutting friction drop by up to $75\%$ vs. a dead-end header. Slope **1:100 in flow direction**, tap branches off the **top** via a $180^\circ$ **gooseneck**, and fit full-diameter **drip legs** at low points. Main velocity $6\text{ to }10\text{ m/s}$; main drop $\le 7\text{ to }15\text{ kPa}$; total drop $< 10\%$.
- **Industrial gases:** Supplied by cylinder manifolds ($150\text{ to }200\text{ bar}$), cryogenic bulk tanks with vaporizers, or PSA/membrane $\text{N}_2$ skids. Bans: no oil/grease in **$\text{O}_2$** (autoignition); no unalloyed copper ($> 62\text{ to }65\%$ Cu, forms explosive copper acetylide) and $P < 15\text{ psig}$ ($103\text{ kPa(g)}$) in **$\text{C}_2\text{H}_2$**; no copper/brass in **$\text{NH}_3$** (use iron/steel). PSME Code requires automatic shutoff on heavier-than-air fuel gases (propane, butane).
- **Ultrasonic leak detector:** Acoustic detector ($\sim 40\text{ kHz}$, range $20\text{ to }100\text{ kHz}$) locating turbulent air leaks above shop noise.

![[ipe-air-01-plant-air-train.png|420]]
*Plant compressed-air train from intake louver to point-of-use FRL.*

![[ipe-air-04-distribution-ring-vs-deadend.png|420]]
*Dead-end vs. ring-main header, 1:100 slope, top-takeoff gooseneck, and drip leg.*

| Fluid | PSME / Capote & Mandawe | ANSI/ASME A13.1 |
| :---- | :---- | :---- |
| Compressed Air | Light blue | Blue |
| Water | Green | Green |
| Steam | Silver-grey | Yellow ($> 150\ ^\circ\text{F}$) |
| Gases (general) | Yellow ochre | Yellow |
| Acetylene | Orange (PD 1096) | Yellow |
| Ammonia ($\text{NH}_3$) | Yellow (newer PSME) | Yellow |
| Oils (fuel, lube) | Brown | Brown |
| Fire Fighting | Safety red | Red |

> [!tip] Quick fact Headers run at **110 to 130 psig** ($760\text{ to }900\text{ kPa(g)}$) so tools rated at **70 to 90 psig** ($480\text{ to }620\text{ kPa(g)}$) receive full working pressure after dryer, filter, pipe, and hose losses.

## 2. Formulas

**Plant air demand and site FAD** $$Q_{\text{design,std}} = \left(\sum N_i Q_{\text{tool},i} LF_i\right) u_{\text{sim}}(1 + f_{\text{leak}})(1 + f_{\text{exp}}) \qquad Q_{\text{FAD,site}} = Q_{\text{std}}\left(\frac{P_{\text{std}}}{P_1}\right)\left(\frac{T_1}{T_{\text{std}}}\right)$$ $Q$ ($\text{m}^3/\text{min}$ or $\text{L/s}$); $P$ ($\text{kPa abs}$); $T$ ($\text{K}$); factors dimensionless.

**Receiver storage volume and pump-up time** $$V = \frac{Q_{\text{net}},P_{\text{atm}},t}{P_{\max} - P_{\min}} \qquad t_{\text{pump}} = \frac{V,(P_2 - P_1)}{Q_{\text{FAD}},P_{\text{atm}}}$$ $V$ ($\text{m}^3$); $Q_{\text{net}} = Q_{\text{demand}} - Q_{\text{comp}}$ ($\text{m}^3/\text{min}$ FAD); $t$ ($\text{min}$); $P_{\text{atm}}, \Delta P$ matching units. Screw-compressor sizing rule: $V\ (\text{L}) \approx 10\text{ to }15 \times Q_{\text{FAD}}\ (\text{L/s})$.

**Receiver shell and air-pipe thickness** $$t = \frac{P,R}{S,E - 0.6,P} + C \quad (\text{ASME UG-27}) \qquad t = \frac{P,D}{2,S} \quad (\text{thin-wall}) \qquad t_m = \frac{P,D_o}{2,S + 0.8,P} + C \quad (\text{pipe } \le 232\ ^\circ\text{C})$$ $R = D_i/2$ inside radius ($\text{mm}$); $D_o$ pipe OD ($\text{mm}$); $P, S$ matching units ($\text{MPa}$ or $\text{psi}$); $E$ weld efficiency ($1.00$ full, $0.85$ spot, $0.70$ none); $C$ corrosion allowance ($1.5\text{ to }3.0\text{ mm}$).

![[ipe-air-02-receiver-sizing-and-stress.png|420]]
*Receiver load/unload pressure cycle and ASME VIII UG-27 hoop-stress free body.*

**Aftercooler and dryer condensation** $$\omega_1 = 0.622,\frac{\phi_1 P_{\text{sat}}(T_1)}{P_1 - \phi_1 P_{\text{sat}}(T_1)} \qquad \omega_2 = 0.622,\frac{P_{\text{sat}}(T_2)}{P_2 - P_{\text{sat}}(T_2)} \qquad \dot{m}_a = \frac{(P_1 - P_{v1})Q_1}{R_a T_1} \qquad \dot{m}_{\text{cond}} = \dot{m}_a(\omega_1 - \omega_2)$$ $\omega$ ($\text{kg H}_2\text{O/kg da}$); $P$ ($\text{kPa}$); $R_a = 0.2870\text{ kJ/(kg}\cdot\text{K)}$; $T_1$ ($\text{K}$).

![[ipe-air-03-dewpoint-iso8573.png|420]]
*Saturated water vapor content vs. Pressure Dew Point across ISO 8573-1 Water Classes 1 to 4.*

**Choked leak flow and intake cooling** $$\dot{m}_{\text{leak}} = C_d,A,P_{\text{abs}}\sqrt{\frac{k}{R,T_{\text{line}}}\left(\frac{2}{k+1}\right)^{\frac{k+1}{k-1}}} \qquad Q_{\text{leak}} = \frac{\dot{m}_{\text{leak}}}{\rho_{\text{atm}}} \qquad \%\text{Power drop} \approx \frac{\Delta T_{\text{inlet}}}{3\ ^\circ\text{C}} \times 1\%$$ Choked for air ($k = 1.4$) above $90.5\text{ kPa(g)}$ ($P_{\text{atm}}/P_{\text{abs}} < 0.5283$). $C_d \approx 0.61\text{ to }0.65$; $A = \frac{\pi}{4}d^2$ ($\text{m}^2$); $P_{\text{abs}}$ ($\text{Pa}$); $R = 287\text{ J/(kg}\cdot\text{K)}$; specific power $\approx 6.0\text{ to }7.0\text{ kW}/(\text{m}^3/\text{min})$. Dropping discharge pressure by $1\text{ bar}$ saves $6\text{ to }8\%$ power.

![[ipe-air-06-energy-leak-optimization.png|420]]
*Choked free-air leak rate vs. orifice diameter and intake cooling power savings.*

## 3. Worked answers

**1. Plant air demand and site FAD** Given: 6 wrenches ($0.45\text{ m}^3/\text{min}$, $LF=0.35$), 3 grinders ($0.85$, $0.60$), 2 clamps ($0.60$, $0.80$) at $101.325\text{ kPa}$, $20\ ^\circ\text{C}$; $u_{\text{sim}}=0.85$; $f_{\text{leak}}=0.10$; $f_{\text{exp}}=0.15$; site $98.0\text{ kPa}$, $35\ ^\circ\text{C}$. $$\sum N_i Q_i LF_i = 6(0.45)(0.35) + 3(0.85)(0.60) + 2(0.60)(0.80) = 3.435\text{ m}^3/\text{min}$$ $$Q_{\text{design,std}} = (3.435\text{ m}^3/\text{min})(0.85)(1.10)(1.15) = \boxed{3.69\text{ m}^3/\text{min FAD}}$$ $$Q_{\text{FAD,site}} = (3.6935\text{ m}^3/\text{min})\left(\frac{101.325\text{ kPa}}{98.0\text{ kPa}}\right)\left(\frac{308.15\text{ K}}{293.15\text{ K}}\right) = \boxed{4.01\text{ m}^3/\text{min FAD}}$$

**2. Receiver sizing, ASME UG-27 thickness, and pump-up time** Given: (a) $Q_{\text{net}}=9.0\text{ m}^3/\text{min}$, $t=1.5\text{ min}$, $750\text{ to }650\text{ kPa(g)}$, $P_{\text{atm}}=101.325\text{ kPa}$; (b) $D_i=1500\text{ mm}$, $P=0.85\text{ MPa}$, $S=138\text{ MPa}$, $E=0.85$, $C=1.5\text{ mm}$; (c) $V=22\text{ m}^3$, $19\text{ to }30\text{ bar(g)}$, $P_{\text{atm}}=1.01\text{ bar}$, $Q_{\text{FAD}}=4.306\text{ m}^3/\text{min}$.[^1] $$V = \frac{(9.0\text{ m}^3/\text{min})(101.325\text{ kPa})(1.5\text{ min})}{(750 - 650)\text{ kPa}} = \boxed{13.68\text{ m}^3}$$ $$R = \frac{1500\text{ mm}}{2} = 750\text{ mm}$$ $$t_{\text{ASME}} = \frac{(0.85\text{ MPa})(750\text{ mm})}{(138\text{ MPa})(0.85) - 0.6(0.85\text{ MPa})} + 1.5\text{ mm} = 5.459 + 1.5 = \boxed{6.96\text{ mm}} \quad (\text{use }8\text{ mm plate})$$ $$t_{\text{pump}} = \frac{(22\text{ m}^3)(30 - 19\text{ bar})}{(4.306\text{ m}^3/\text{min})(1.01\text{ bar})} = \boxed{55.64\text{ min}}$$

**3. Aftercooler and dryer moisture condensation** Given: $Q_1=15.0\text{ m}^3/\text{min}$ at $101.325\text{ kPa}$, $32\ ^\circ\text{C}$, $\phi_1=0.80$; aftercooler $800\text{ kPa}$, $35\ ^\circ\text{C}$; dryer $790\text{ kPa}$, $+3\ ^\circ\text{C}$; $P_{\text{sat}}=4.758, 5.627, 0.758\text{ kPa}$. $$P_{v1} = 0.80(4.758\text{ kPa}) = 3.806\text{ kPa} \qquad P_{a1} = 101.325 - 3.806 = 97.519\text{ kPa}$$ $$\dot{m}_a = \frac{(97.519\text{ kPa})(15.0\text{ m}^3/\text{min})}{(0.2870\text{ kJ/(kg}\cdot\text{K)})(305.15\text{ K})} = 16.703\text{ kg dry air/min}$$ $$\omega_1 = 0.622,\frac{3.806}{97.519} = 0.02428 \qquad \omega_2 = 0.622,\frac{5.627}{800 - 5.627} = 0.004406$$ $$\dot{m}_{\text{cond}} = (16.703\text{ kg/min})(0.024278 - 0.004406)(60\text{ min/h}) = \boxed{19.92\text{ kg/h}} \quad (\boxed{81.9\%}\text{ removed})$$ $$\omega_3 = 0.622,\frac{0.758}{790 - 0.758} = 0.000597 \qquad \dot{m}_{\text{dryer}} = (16.703)(0.004406 - 0.000597)(60) = \boxed{3.82\text{ kg/h}}$$

**4. Choked orifice leak cost and intake cooling saving** Given: $d=3.0\text{ mm}$, $C_d=0.65$, $P_{\text{abs}}=801.325\text{ kPa}$, $T_{\text{line}}=30\ ^\circ\text{C}$, $P_{\text{atm}}=101.325\text{ kPa}$, $T_{\text{atm}}=25\ ^\circ\text{C}$, $6.5\text{ kW}/(\text{m}^3/\text{min})$, $6000\text{ h/yr}$, $\text{PHP }10.50/\text{kWh}$; $150\text{ kW}$ intake cooled $36\ ^\circ\text{C}$ to $24\ ^\circ\text{C}$. $$A = \frac{\pi}{4}(0.0030\text{ m})^2 = 7.0686 \times 10^{-6}\text{ m}^2$$ $$\dot{m}_{\text{leak}} = (0.65)(7.0686 \times 10^{-6}\text{ m}^2)(801{,}325\text{ Pa})\sqrt{\frac{1.4}{(287)(303.15)}\left(\frac{2}{2.4}\right)^6} = 0.008547\text{ kg/s}$$ $$\rho_{\text{atm}} = \frac{101{,}325\text{ Pa}}{(287\text{ J/(kg}\cdot\text{K)})(298.15\text{ K})} = 1.1841\text{ kg/m}^3$$ $$Q_{\text{leak}} = \frac{0.008547\text{ kg/s}}{1.1841\text{ kg/m}^3} \times 60\text{ s/min} = \boxed{0.433\text{ m}^3/\text{min FAD}}$$ $$P_{\text{wasted}} = (0.4331)(6.5) = \boxed{2.815\text{ kW}} \qquad \text{Cost} = (2.815)(6000)(10.50) = \boxed{\text{PHP }177{,}341/\text{yr}}$$ $$\text{Intake saving} = \frac{36 - 24}{3} \times 1\% = \boxed{4.00\%} \quad (0.04 \times 150 = \boxed{6.00\text{ kW}};\ \text{exact }12/309.15 = 3.88\%)$$

## 4. Traps

1. **Absolute vs. gauge pressure:** Use absolute pressure in FAD conversion, receiver $P_{\text{atm}}$, and choked leak flow; only $\Delta P = P_{\max} - P_{\min}$ cancels gauge offsets.
2. **Radius $R$ vs. diameter $D$:** ASME UG-27 uses inside radius $R = D_i/2$; thin-wall $PD/(2S)$ uses diameter $D$.
3. **Pipe OD vs. vessel ID:** Air pipe wall thickness uses outside diameter $D_o$; ASME UG-27 receivers use inside radius $R$.
4. **Diversity factor split:** Air handbooks use simultaneity $\le 1.0$ (multiply load); power-plant economics uses Diversity Factor $\ge 1.0$ (divide demand sum).
5. **$P_{\text{sat}}$ depends only on temperature:** Never multiply $P_{\text{sat}}$ by the pressure ratio $P_2/P_1$.
6. **Refrigerated dryer freeze floor:** Stops at $+2\text{ to }+3\ ^\circ\text{C}$ PDP (icing below $0\ ^\circ\text{C}$); sub-zero PDP needs desiccant or membrane dryers.
7. **Adsorption vs. absorption:** Solid twin-tower desiccants dry by physical **adsorption**; deliquescent salt tablets dry by chemical **absorption**.
8. **Pipe color splits:** PSME keys Air as **Light blue**, Gases as **Yellow ochre**, Acetylene as **Orange** (PD 1096), Ammonia as **Yellow**; ASME A13.1 uses **Yellow** for all flammable and toxic gases.
9. **Industrial gas bans:** No oil/grease in $\text{O}_2$; no unalloyed copper ($> 62\text{ to }65\%$ Cu) and $P < 15\text{ psig}$ in $\text{C}_2\text{H}_2$; no copper/brass in $\text{NH}_3$.
10. **Intake cooling condition:** The $1\%$ power drop per $3\ ^\circ\text{C}$ cooler intake applies to a fixed **mass** flow; use Kelvin for exact ratios.

[^1]: Capote & Mandawe (*IPE*, Prob. 22, p. II-22) prints $55.306\text{ min}$ as choice B due to intermediate rounding; exact calculation gives $55.64\text{ min}$.
