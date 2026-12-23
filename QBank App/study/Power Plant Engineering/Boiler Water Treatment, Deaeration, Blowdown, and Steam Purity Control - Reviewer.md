---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Boilers & steam generators"
board-subject: PIPE
drill: ppe-boiler-water-treatment
tags:
  - pipe
  - boilers
  - water-treatment
  - reviewer
---

# Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control - Reviewer

> [!abstract] What this lesson asks for
> - Match external makeup trains and ASME or PSME water limits to drum pressure, and size RO and mixed-bed units.
> - Solve pressurized deaerator mass and energy balances and compute minimum BFP elevation head.
> - Select oxygen scavengers, condensate amines, and internal drum chemistry programs by pressure.
> - Find the governing blowdown impurity, continuous blowdown from steam output, and unrecovered fuel penalty.
> - Size two-stage blowdown heat recovery (flash tank and heat exchanger) and annual fuel savings.
> - Separate mechanical from vaporous silica carryover and check attemperator spray contamination against turbine limits.

Full treatment, derivations, and every worked step: [[Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control]].

## 1. Terms

- **Inverse solubility:** Solubility of $\text{CaSO}_4$, $\text{MgSO}_4$, and $\text{CaCO}_3$ drops as temperature rises, baking low-conductivity scale onto the hottest furnace tubes.
- **Feedwater vs. make-up:** Feedwater blends returned condensate with treated make-up replacing blowdown, vent steam, sootblowing, and leaks.
- **External vs. internal treatment:** External treatment removes suspended solids, hardness, dissolved salts, and silica before the boiler; internal treatment conditions water inside the feedline, drum, and condensate piping.
- **External makeup trains by drum pressure:** Clarification plus Na-zeolite softener ($0$ to $2.0\text{ MPa}$, removes hardness but keeps TDS unchanged); RO or 2-bed demineralizer ($2.1$ to $6.2\text{ MPa}$); UF, RO, and mixed-bed polisher ($6.3$ to $10.3\text{ MPa}$); double-pass RO, mixed-bed, and full-flow condensate polishing ($> 13.8\text{ MPa}$ and supercritical).

![[bwt-01-external-treatment-trains.webp|420]]
*External boiler makeup treatment trains by boiler pressure class.*

- **Thermal deaerator:** Direct-contact open feedwater heater that heats water to $T_{\text{sat}}(p_{\text{da}})$ so $p_{\text{O}_2} \to 0$, cutting dissolved $\text{O}_2$ to $\le 7\text{ ppb}$ and venting $\text{CO}_2$. Pressurized shells ($0.15$ to $0.80\text{ MPa abs}$) block air in-leakage and hold a protective steam blanket.
- **Oxygen scavengers:** Injected at the deaerator outlet. $\text{Na}_2\text{SO}_3$ ($\le 6.2\text{ MPa}$) adds $\text{Na}_2\text{SO}_4$ solids and decomposes above $6.2\text{ MPa}$ ($278\ ^\circ\text{C}$) into corrosive $\text{SO}_2$ and $\text{H}_2\text{S}$. $\text{N}_2\text{H}_4$, carbohydrazide, or DEHA ($> 6.2\text{ MPa}$) add zero solids.
- **Condensate amines:** Neutralizing amines (morpholine, cyclohexylamine, ammonia) hold condensate pH at $8.5$ to $9.2$ against $\text{H}_2\text{CO}_3$ grooving; filming amines (octadecylamine) form a hydrophobic wall barrier.
- **Magnetite window and drum corrosion:** Protective $\text{Fe}_3\text{O}_4$ is stable from $\text{pH } 9.5$ to $11.5$. Below $\text{pH } 7$ under deposits, **hydrogen damage** forms grain-boundary methane and causes brittle failure with zero wall thinning. Above $\text{pH } 12$, free $\text{NaOH}$ causes **caustic gouging** and intergranular **caustic embrittlement**.

![[bwt-03-internal-chemistry-corrosion-map.webp|420]]
*Carbon-steel corrosion versus boiler-water pH and coordinated phosphate-pH control map.*

- **Internal drum programs:** Conventional phosphate-hydroxide ($< 6\text{ MPa}$, $\text{pH } 10.5$ to $11.5$); coordinated/congruent phosphate ($6$ to $16\text{ MPa}$, $\text{Na}:\text{PO}_4 = 2.6$ to $2.8$, zero free $\text{NaOH}$); All-Volatile Treatment, AVT ($> 14\text{ MPa}$/supercritical, $\text{NH}_3$ + $\text{N}_2\text{H}_4$, zero solids); Oxygenated Treatment, OT (all-ferrous supercritical, $30$ to $150\text{ ppb O}_2$, $\text{pH } 8.0$ to $8.5$).
- **Continuous vs. intermittent blowdown:** Continuous surface blowdown (CBD) skims $50$ to $100\text{ mm}$ below drum water level to control TDS, silica, and alkalinity and feeds heat recovery. Intermittent bottom blowdown flushes mud-drum sludge briefly at lightest load into a vented blowdown tank.
- **Foaming vs. priming:** Foaming is chemical froth from high TDS, alkalinity, suspended solids, or oil. Priming is mechanical slugging of water into steam from load swings, high water level, or uneven firing.
- **Mechanical vs. vaporous carryover:** Mechanical carryover is entrained droplets removed by primary cyclones and secondary chevron dryers. Vaporous carryover is silica dissolving directly into dry steam above $4.0\text{ MPa}$ ($K_{\text{SiO}_2}$).

>
> [!tip] Quick fact PSME Code baseline (low-pressure industrial boilers): feedwater hardness $0$ to $10\text{ ppm}$, boiler $\text{pH } 10$ to $11$ ($\sim 10.5$), unpressurized feed tank $\sim 85\ ^\circ\text{C}$, hotwell $\ge 1{,}220\text{ mm}$ ($4\text{ ft}$) above the feed pump. On the feedline, the **feed-stop valve** sits closest to the boiler; the **feed-check valve** sits upstream (pump side).

## 2. Formulas

**External RO and resin** ($Q$ in $\text{m}^3/\text{h}$, $C$ in $\text{mg/L}=10^{-3}\text{ kg/m}^3$, $\text{Cap}$ in $\text{kg CaCO}_3/\text{m}^3$): $$R = \frac{Q_p}{Q_f}, \qquad \text{SR} = 1 - \frac{C_p}{C_f}, \qquad C_r = \frac{Q_f C_f - Q_p C_p}{Q_r}, \qquad t_{\text{run}} = \frac{V_{\text{resin}}\cdot\text{Cap}}{Q_p C_p \times 10^{-3}}$$

**Deaerator balance and BFP elevation** ($\dot m$ in $\text{kg/s}$, $h$ in $\text{kJ/kg}$, heads in $\text{m}$; Henry's law $C_i = k_H(T)p_i$): $$\dot m_s = \frac{\dot m_{fw}(h_{f,\text{da}} - h_c) + \dot m_v(h_{g,\text{da}} - h_c)}{h_s - h_c}, \qquad \dot m_c = \dot m_{fw} + \dot m_v - \dot m_s$$ $$\text{NPSH}_A = Z_{\text{da}} - h_{\text{loss}} \ge \text{NPSH}_R + \Delta Z_{\text{margin}}$$ Saturated storage ($p_{\text{da}} = p_v$) makes the pressure-head margin zero.

![[bwt-02-deaerator-cutaway-balance.webp|420]]
*Pressurized spray-tray deaerator cutaway, control-volume balance, and BFP elevation $Z_{\text{da}}$.*

**Scavenger stoichiometry:** $7.88\text{ mg Na}_2\text{SO}_3/\text{mg O}_2$ (forms $8.88\text{ mg Na}_2\text{SO}_4/\text{mg O}_2$); $1.00\text{ mg N}_2\text{H}_4/\text{mg O}_2$ (zero solids). Multiply by $(1+\text{excess})$.

**Blowdown and efficiency penalty** ($\dot m$ in $\text{kg/h}$, $h, Q_h$ in $\text{kJ/kg}$, $\dot Q$ in $\text{kW}$): $$\text{COC}_{\text{gov}} = \min_i\left(\frac{C_{B,i}}{C_{F,i}}\right), \qquad b = \frac{1}{\text{COC}_{\text{gov}}}, \qquad \dot m_{bo} = \dot m_s\frac{b}{1-b} = \frac{\dot m_s}{\text{COC}_{\text{gov}}-1}$$ $$\dot Q_{bo} = \frac{\dot m_{bo}(h_{f,\text{drum}} - h_{fw})}{3{,}600}, \qquad \eta_{b,\text{useful}} = \frac{\dot m_s(h_s - h_{fw})}{\dot m_f Q_h}$$

**Two-stage blowdown heat recovery** ($c_p$ in $\text{kJ/(kg}\cdot\text{K)}$, $N_{\text{hr}}$ in $\text{h/yr}$): $$x_f = \frac{h_{f,\text{drum}} - h_{f,\text{fl}}}{h_{fg,\text{fl}}}, \qquad \dot m_{\text{flash}} = x_f\dot m_{bo}, \qquad \dot m_{\text{drain}} = (1-x_f)\dot m_{bo}$$ $$\dot Q_{\text{rec}} = \frac{\dot m_{\text{flash}}(h_{g,\text{fl}} - h_{mu,\text{in}}) + \dot m_{\text{drain}}(h_{f,\text{fl}} - h_{\text{drain,out}})}{3{,}600}, \qquad \Delta m_{f,\text{yr}} = \frac{\dot Q_{\text{rec}}\times 3{,}600\times N_{\text{hr}}}{\eta_b Q_h}$$ Heat exchanger rise: $\dot Q_{\text{hx}} = \dot m_{mu}c_p(T_{mu,\text{out}} - T_{mu,\text{in}})/3{,}600$.

![[bwt-05-blowdown-heat-recovery-loop.webp|420]]
*Two-stage continuous blowdown heat recovery: flash tank and counterflow heat exchanger.*

**Carryover and attemperator spray** (turbine limits: $\text{SiO}_2 \le 20\text{ ppb}$, $\text{Na} \le 5$ to $10\text{ ppb}$, cation cond. $\le 0.2\ \mu\text{S/cm}$): $$C_{s,\text{total}} = (m_c + K)C_B, \qquad C_{s,\text{final}} = (1 - f_{\text{spray}})C_{s,\text{drum}} + f_{\text{spray}}C_{\text{spray}}$$

![[bwt-06-drum-internals-and-silica-volatility.webp|420]]
*High-pressure steam drum internals and silica distribution ratio $K_{\text{SiO}_2}$ versus pressure.*

## 3. Worked answers

**1. RO and mixed-bed sizing.** Given: $Q_p=18.0\text{ m}^3/\text{h}$, $C_f=320\text{ mg/L}$, $R=0.80$, $\text{SR}=0.975$, $V_{\text{resin}}=2.0\text{ m}^3$, $\text{Cap}=30.0\text{ kg/m}^3$.

- $Q_f = 18.0/0.80 = \boxed{22.50\text{ m}^3/\text{h}}$; $Q_r = 22.50 - 18.0 = \boxed{4.50\text{ m}^3/\text{h}}$
- $C_p = 320(1-0.975) = \boxed{8.00\text{ mg/L}}$; $C_r = [22.50(320)-18.0(8.00)]/4.50 = \boxed{1{,}568\text{ mg/L}}$
- $t_{\text{run}} = (2.0\times 30.0)/(18.0\times 8.00\times 10^{-3}) = \boxed{416.7\text{ h}}$ ($17.36\text{ d}$; $40\times$ longer than $10.42\text{ h}$ without RO)

**2. Deaerator balance and BFP head.** Given: $\dot m_{fw}=85.0\text{ kg/s}$, $\dot m_v=0.2125\text{ kg/s}$, $h_{f,\text{da}}=604.72$, $h_{g,\text{da}}=2{,}738.06$, $h_s=2{,}818.64$, $h_c=272.39\text{ kJ/kg}$, $\text{NPSH}_R=7.5\text{ m}$, $h_{\text{loss}}=1.8\text{ m}$, $\Delta Z=2.5\text{ m}$.

- $\dot m_s = [85.0(604.72-272.39)+0.2125(2{,}738.06-272.39)]/(2{,}818.64-272.39) = \boxed{11.30\text{ kg/s}}$
- $\dot m_c = 85.0 + 0.2125 - 11.30 = \boxed{73.91\text{ kg/s}}$
- $Z_{\min,\text{steady}} = 7.5 + 1.8 = \boxed{9.3\text{ m}}$; $Z_{\text{design}} = 9.3 + 2.5 = \boxed{11.8\text{ m}}$

**3. Scavenger dosing.** Given: $\dot m_{fw}=50{,}000\text{ kg/h}$, $\text{O}_2=0.015\text{ mg/kg}$, $\text{Na}_2\text{SO}_3$ ($15\%$ excess, $r=7.878$), $\text{N}_2\text{H}_4$ ($20\%$ excess, $r=1.002$), $\text{COC}=20$.

- $\dot m_{\text{O}_2} = 50{,}000(24)(0.015)(10^{-3}) = \boxed{18.00\text{ g/day}}$
- $\text{Na}_2\text{SO}_3$: $0.015(7.878)(1.15) = \boxed{0.1359\text{ ppm}}$ ($\boxed{0.163\text{ kg/day}}$); $\Delta\text{TDS}_{\text{drum}} = 20[0.015(8.878)+0.015(7.878)(0.15)] = \boxed{3.02\text{ ppm}}$
- $\text{N}_2\text{H}_4$: $0.015(1.002)(1.20) = \boxed{0.0180\text{ ppm}}$ ($\boxed{0.0216\text{ kg/day}}$); $\Delta\text{TDS} = \boxed{0\text{ ppm}}$

**4. Multi-constraint blowdown.** Given: $\dot m_s=25{,}000\text{ kg/h}$, $h_s=3{,}261.36$, $h_{bo}=1{,}087.43$, $h_{fw}=548.92\text{ kJ/kg}$, $Q_h=42{,}500\text{ kJ/kg}$, $\eta_{\text{abs}}=0.86$; TDS $120/2{,}000$, $\text{SiO}_2$ $2.5/30$, Alk $35/400\text{ ppm}$.

- $\text{COC}_{\text{TDS}}=16.67$, $\text{COC}_{\text{SiO}_2}=12.00$, $\text{COC}_{\text{Alk}}=400/35 = \boxed{11.43}$ (alkalinity governs, $b=8.75\%$)
- $\dot m_{bo} = 25{,}000(0.0875)/(1-0.0875) = \boxed{2{,}397\text{ kg/h}}$; $\dot m_{fw} = \boxed{27{,}397\text{ kg/h}}$
- $\dot Q_{bo} = 2{,}397.3(1{,}087.43-548.92)/3{,}600 = \boxed{358.6\text{ kW}}$; $\dot m_{f,bo} = 358.6(3{,}600)/(0.86\times 42{,}500) = \boxed{35.3\text{ kg/h}}$
- $\dot Q_{\text{steam}} = 18{,}836.4\text{ kW}$; $\dot m_f = 1{,}890.6\text{ kg/h}$; $\eta_{b,\text{useful}} = 18{,}836.4(3{,}600)/(1{,}890.6\times 42{,}500) = \boxed{84.39\%}$

**5. Two-stage blowdown recovery.** Given: $\dot m_{bo}=2{,}400\text{ kg/h}$, $h_{f,\text{drum}}=1{,}087.43$, $h_{f,\text{fl}}=535.35$, $h_{g,\text{fl}}=2{,}716.50$, $h_{fg,\text{fl}}=2{,}181.15$, $h_{mu,\text{in}}=105.07$, $h_{\text{drain,out}}=188.65\text{ kJ/kg}$, $\dot m_{mu}=4{,}800\text{ kg/h}$ at $25\ ^\circ\text{C}$, $N_{\text{hr}}=8{,}000\text{ h/yr}$, $\eta_b=0.85$, $Q_h=42{,}500\text{ kJ/kg}$.

- $x_f = (1{,}087.43-535.35)/2{,}181.15 = \boxed{25.31\%}$; $\dot m_{\text{flash}}=\boxed{607.5\text{ kg/h}}$; $\dot m_{\text{drain}}=\boxed{1{,}792.5\text{ kg/h}}$
- $\dot Q_{\text{flash}} = 607.5(2{,}716.50-105.07)/3{,}600 = \boxed{440.7\text{ kW}}$; $\dot Q_{\text{hx}} = 1{,}792.5(535.35-188.65)/3{,}600 = \boxed{172.6\text{ kW}}$
- $T_{mu,\text{out}} = 25.0 + 172.6(3{,}600)/(4{,}800\times 4.184) = \boxed{55.95\ ^\circ\text{C}}$; $\dot Q_{\text{rec}} = \boxed{613.3\text{ kW}}$ ($\eta_{\text{rec}}=\boxed{93.6\%}$)
- $\Delta m_{f,\text{yr}} = 613.3(3{,}600)(8{,}000)/(0.85\times 42{,}500) = \boxed{488.9\text{ tonnes/yr}}$

**6. Silica carryover and spray water.** Given: $\dot m_s=180{,}000\text{ kg/h}$ ($8{,}000\text{ h/yr}$), drum $\text{TDS}=60\text{ ppm}$, $\text{SiO}_2=1.8\text{ ppm}$, $m_c=0.0005$, $K_{\text{SiO}_2}=0.010$, $f_{\text{spray}}=0.04$.

- $C_{s,\text{TDS,mech}} = 0.0005(60) = \boxed{30.0\text{ ppb}}$; $C_{s,\text{SiO}_2,\text{tot}} = (0.0005+0.010)(1.8) = \boxed{18.90\text{ ppb}}$ ($\le 20\text{ ppb}$, pass)
- Pure spray ($0.05\text{ ppm}$): $C_{s,\text{final}} = 0.96(0.0300)+0.04(0.05) = \boxed{30.8\text{ ppb}}$ ($\boxed{44.4\text{ kg/yr}}$)
- Contaminated spray ($15.0\text{ ppm}$): $C_{s,\text{final}} = 0.96(0.0300)+0.04(15.0) = \boxed{629\text{ ppb}}$ ($\boxed{905.5\text{ kg/yr}}$)

## 4. Traps

- **Blowdown denominator:** $b = C_F/C_B$ is a fraction of feedwater; when steam flow $\dot m_s$ is given, use $\dot m_{bo} = \dot m_s/(\text{COC}-1)$, never $b,\dot m_s$.
- **Single-impurity check:** Always compute COC for every listed impurity (TDS, silica, alkalinity) and pick the smallest COC.
- **Zeolite TDS myth:** Sodium-zeolite swaps $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ for $\text{Na}^+$; TDS stays nearly constant and blowdown does not drop.
- **Sulfite ceiling:** Above $6.2\text{ MPa}$ ($900\text{ psig}$), $\text{Na}_2\text{SO}_3$ decomposes into corrosive $\text{SO}_2$ and $\text{H}_2\text{S}$; use hydrazine or volatile organics.
- **Deaerator NPSH pressure term:** Stored deaerator water is saturated ($p_{\text{da}} = p_v$), so static height $Z_{\text{da}}$ must supply all of $\text{NPSH}_R + h_{\text{loss}}$.
- **Feedline valve order:** Feed-stop valve sits closest to the boiler; feed-check valve sits upstream on the pump side.
- **Bottom blowdown timing and routing:** Blow down at lightest load into a vented blowdown tank, never at peak load or into a CBD heat exchanger.
- **Uncooled drum samples:** Cool salinometer-cock water to $\sim 25\ ^\circ\text{C}$ before testing; flashing inflates TDS and shifts pH.
- **Dry steam silica trap:** Above $4.0\text{ MPa}$, vaporous silica dominates mechanical carryover; dry steam ($x = 1$) still carries silica unless drum $\text{SiO}_2$ is lowered.
- **Attemperator spray purity:** Spray water bypasses the steam drum, sending $100\%$ of its solids into the superheater and turbine.
- **Unit and flash-energy slips:** Use $1\text{ ppm} = 1\text{ mg/L} = 10^{-3}\text{ kg/m}^3 = 10^{-6}\text{ kg/kg}$, and credit flash steam as $\dot m_{\text{flash}}(h_{g,\text{fl}} - h_{mu,\text{in}})$, not $\dot m_{bo}(h_{f,\text{drum}} - h_{f,\text{fl}})$.
