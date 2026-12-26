---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Refrigeration Systems
topic: "Vapor-compression cycle"
drill: ref-vapor-compression-refrigeration
board-subject: PIPE
tags:
  - refrigeration-systems
  - reviewer
  - vapor-compression
---

# Vapor Compression Refrigeration - Reviewer

> [!abstract] What this lesson asks for
> - Name the four circuit parts and their cycle states.
> - Compute refrigerating effect, mass flow, compressor work, heat rejected, COP, power per ton, and flash vapor quality.
> - Solve chilled-water and condenser cooling-water heat balances, including $\Delta t$ conversions and approach.
> - Evaluate reversed Carnot refrigerator and heat pump COP and work.
> - Size reciprocating compressors from displacement, clearance, and volumetric efficiency, and scale speed at constant capacity.
> - Compare liquid subcooling with suction-vapor superheating.
> - Calculate product cooling, freezing, ice-plant, and cold-storage loads.

Full treatment and derivations: [[Vapor Compression Refrigeration]].

## 1. Terms

- **Refrigeration:** Removing heat to keep a space or substance below surrounding temperature.
- **Compressor:** Raises evaporator vapor to condenser pressure. Reciprocating and rotary are positive displacement; centrifugal acts by centrifugal force.
- **Condenser:** Desuperheats and liquefies discharge vapor by rejecting heat to air or water.
- **Expansion valve:** Throttles liquid to evaporator pressure at constant enthalpy ($h_4=h_3$) and meters flow.
- **Evaporator:** Cold boiling refrigerant absorbs heat from air, water, or product.
- **Ton of refrigeration (TR):** Heat rate to freeze 1 short ton (2000 lb, 907 kg) of water at 0 °C in 24 h: 3.516 kW (12 000 Btu/h, 211 kJ/min).
- **Quality after expansion ($x$):** Fraction of liquid flashing to vapor during throttling.
- **Approach:** Condenser temperature minus leaving cooling-water temperature ($t_{\text{cond}}=t_{\text{out}}+\text{approach}$).
- **Subcooling:** Cooling liquid below saturation before the valve; raises RE and COP with no change in compressor work per kg.
- **Superheating (useful cooling):** Heating suction vapor inside the cooled space; raises RE, work, and suction volume.
- **Superheating (no useful cooling):** Heating suction vapor outside the cooled space; no RE gain, higher suction volume, lower capacity and COP.
- **Clearance ($c$):** Clearance volume divided by piston displacement ($V_c/V_D$).

![[ref-01-vapor-compression-circuit.png|420]]
*Simple vapor compression circuit, states 1 to 4. Capote, p. V-2.*

| Path | Standard-cycle process |
| :---- | :---- |
| 1 to 2 | Isentropic compression, saturated vapor to condenser pressure |
| 2 to 3 | Constant-pressure condensation to saturated liquid |
| 3 to 4 | Irreversible constant-enthalpy throttling ($h_4=h_3$) |
| 4 to 1 | Constant-pressure evaporation to saturated vapor |

![[ref-03-t-s-simple-cycle.png|420]]
*T-s diagram of the simple cycle, states 1 to 4. Capote, p. V-4.*

## 2. Formulas

**Standard cycle** ($m$ in kg/s, $h$ in kJ/kg, $v$ in $\text{m}^3/\text{kg}$, 1 TR = 3.516 kW = 211 kJ/min):

$$\text{RE}=h_1-h_4, \qquad h_4=h_3=h_f+xh_{fg}, \qquad x=\frac{h_3-h_f}{h_{fg}}$$

$$Q_A=m(h_1-h_4), \qquad \text{TR}=\frac{Q_A}{3.516}, \qquad W_c=m(h_2-h_1)$$

$$Q_R=m(h_2-h_3)=Q_A+W_c, \qquad \text{COP}=\frac{Q_A}{W_c}=\frac{h_1-h_4}{h_2-h_1}$$

- Power per ton: $3.516/\text{COP}$ kW/TR; per kW cooling: $1/\text{COP}$.
- Mass flow per ton: $m'=211/(h_1-h_4)$ kg/(min$\cdot$TR).
- Suction volume flow: $V_1'=mv_1$ ($\text{m}^3/\text{s}$).

**Water side** ($c_p=4.187\text{ kJ/(kg}\cdot\text{K)}$, 1 L = 1 kg, 1 gal = 3.785 L):

$$Q=m_w c_p \Delta t, \qquad \Delta t,(^\circ\text{C})=\frac{5}{9}\Delta t,(^\circ\text{F})$$

**Reversed Carnot** ($T$ in K; add 273 on ALCO items):

$$\text{COP}_R=\frac{Q_L}{W}=\frac{T_L}{T_H-T_L}, \qquad \text{COP}_{\text{HP}}=\frac{Q_H}{W}=\frac{T_H}{T_H-T_L}=\text{COP}_R+1$$

- Entropy form: $Q_L=T_L\Delta s$, $Q_H=T_H\Delta s$, $W=(T_H-T_L)\Delta s$.

![[ref-04-cop-carnot-refrigerator-vs-heat-pump.png|420]]
*Reversed Carnot cycle on T-s, refrigerator vs. heat pump COP. Standard textbook result.*

**Compressor** ($D,L$ in m, $N$ in rpm, $n$ cylinders; $\times 2$ if double-acting):

$$V_D=\frac{\pi D^2}{4}LNn, \qquad e_{va}=\frac{V_1'}{V_D}, \qquad e_{vc}=1+c-c\left(\frac{P_2}{P_1}\right)^{1/k}=1+c-c\frac{v_1}{v_2}$$

- Compression efficiency: isentropic work / actual work. Mechanical efficiency: indicated / brake power.

![[ref-05-compressor-clearance-pv.png|420]]
*P-V sketch of a reciprocating compressor with clearance. Capote, p. V-6.*

**Cycle modifications:**

- Subcooled ($3',4'$): $\text{COP}=(h_1-h_{4'})/(h_2-h_1)$.
- Superheated, useful cooling ($1',2'$): $\text{COP}=(h_{1'}-h_4)/(h_{2'}-h_{1'})$.
- Superheated, no useful cooling: $\text{RE}=h_1-h_4$ unchanged.

![[ref-02-p-h-diagram-subcool-superheat.png|420]]
*p-h diagram with subcooling (3 to 3') and superheating (1 to 1'). Capote, pp. V-7 to V-8.*

**Product load and ice** (short ton = 907 kg; $c_{\text{ice}}=2.093\text{ kJ/(kg}\cdot\text{K)}$, ALCO uses 2.09; $L=335\text{ kJ/kg}$ = 144 Btu/lb):

$$Q=m\left[c_1(t_1-t_f)+L+c_2(t_f-t_2)\right]$$

Divide kJ by seconds ($24\times3600$ per day, 3600 per hour); multiply by $(1+\text{loss fraction})$.

## 3. Worked answers

**1. COP and mass flow (ALCO Nos. 1, 3)**

- (a) Given: $h_1=1450$, $h_2=1660$, $h_3=h_4=315\text{ kJ/kg}$.
- $\text{COP}=(1450-315)/(1660-1450)=1135/210=\boxed{5.40}$
- (b) Given: $100\text{ TR}$, $\text{RE}=117\text{ kJ/kg}$.
- $m=100(3.516)/117=\boxed{3.01\text{ kg/s}}$

**2. Power, efficiency, heat rejected (ALCO Nos. 5, 6, 7)**

- (a) Given: $100\text{ TR}$, $\text{COP}=5$.
- $W_c=100(3.516)/5=70.32\text{ kW}=70.32/0.746=\boxed{94.26\text{ hp}}$
- (b) Given: $90\text{ TR}$, input $0.97\text{ kW/TR}$, $\text{COP}=5$.
- $W_{\text{ref}}=90(3.516)/5=63.29\text{ kW}$; $P_{\text{in}}=0.97(90)=87.30\text{ kW}$
- $\eta_c=63.29/87.30=\boxed{72.49\%}$
- (c) Given: $90\text{ TR}$, $\eta_c=75\%$.
- $Q_A=90(3.516)=316.44\text{ kW}$; $W_c=0.97(90)(0.75)=65.48\text{ kW}$
- $Q_R=316.44+65.475=\boxed{381.9\text{ kW}}$

**3. Water balances (ALCO Nos. 9, 10, 12)**

- (a) Given: $100\text{ TR}$, $22\ ^\circ\text{C}$ to $2\ ^\circ\text{C}$.
- $m_w=100(3.516)/[4.187(20)]=\boxed{4.20\text{ L/s}}$ [^1]
- (b) Given: $120\text{ gal/min}$, $20\ ^\circ\text{C}$ to $5\ ^\circ\text{C}$.
- $m_w=120(3.785)/60=7.57\text{ kg/s}$
- $Q_A=7.57(4.187)(15)=475.43\text{ kW}$
- $\text{TR}=475.43/3.516=\boxed{135.2\text{ TR}}$
- (c) Given: $Q_R=300\text{ kW}$, $5\text{ L/s}$, $t_{\text{in}}=25\ ^\circ\text{C}$.
- $t_{\text{out}}=25+300/[5(4.187)]=\boxed{39.33\ ^\circ\text{C}}$

**4. Reversed Carnot (ALCO Nos. 21, 38)**

- (a) Given: $50\text{ hp}$, $-5\ ^\circ\text{C}$ to $40\ ^\circ\text{C}$ ($268\text{ K}$ to $313\text{ K}$).
- $\text{COP}_R=268/(313-268)=5.956$
- $Q_A=5.956(50)(0.746)=222.14\text{ kW}$
- $\text{TR}=222.14/3.516=\boxed{63.2\text{ TR}}$
- (b) Given: $-25\ ^\circ\text{C}$ to $72\ ^\circ\text{C}$ ($248\text{ K}$ to $345\text{ K}$), $Q_H=6000\text{ kJ/min}$.
- $\Delta s=6000/345=17.39\text{ kJ/(K}\cdot\text{min)}$
- $W=(345-248)(17.39)/60=\boxed{28.12\text{ kW}}$

**5. Clearance and bore (ALCO Nos. 24, 35)**

- (a) Given: $v_1=0.0482$, $v_2=0.017\text{ m}^3/\text{kg}$, $e_v=90\%$.
- $0.90=1+c-c(0.0482/0.017)=1-1.835c$
- $c=0.10/1.835=\boxed{5.45\%}$
- (b) Given: SA, 6-cyl, $1200\text{ rpm}$, $700\text{ kg/h}$, $D=L$, $e_v=70\%$, $v_1=8.15\text{ ft}^3/\text{lb}$.
- $v_1=8.15(0.062428)=0.5088\text{ m}^3/\text{kg}$
- $V_1'=(700/60)(0.5088)=5.936\text{ m}^3/\text{min}$
- $V_D=5.936/0.70=8.480\text{ m}^3/\text{min}$
- $D=[8.480/((\pi/4)(1200)(6))]^{1/3}=0.1145\text{ m}=\boxed{114.5\text{ mm}}$

**6. Speed change, constant capacity (ALCO No. 50)**

- Given: $40\text{ kW}$, $600\text{ rpm}$, $h_1=189.023$, $h_{f,1300}=87.796$, $h_{f,1400}=91.355\text{ kJ/kg}$.
- $m=40/(189.023-87.796)=0.39515\text{ kg/s}$
- $m'=40/(189.023-91.355)=0.40955\text{ kg/s}$
- $N'=600(0.40955/0.39515)=\boxed{621.9\text{ rpm}}$

**7. Subcooled and superheated NH3 (ALCO No. 36)**

- Given: $87.5\text{ kW}$, 2-cyl, $D/L=0.85$, $1200\text{ rpm}$, $c=5\%$, $h_1=1472$, $h_2=1715$, $h_3=h_4=361.2\text{ kJ/kg}$, $v_1=0.41$, $v_2=0.12\text{ m}^3/\text{kg}$.
- $m=87.5/(1472-361.2)=0.07877\text{ kg/s}$
- $V_1'=0.07877(0.41)(60)=1.938\text{ m}^3/\text{min}$
- $e_v=1+0.05-0.05(0.41/0.12)=0.8792$
- $V_D=1.938/0.8792=2.204\text{ m}^3/\text{min}$
- $D=[2.204(0.85)/((\pi/4)(1200)(2))]^{1/3}=0.09980\text{ m}=\boxed{99.8\text{ mm}}$
- $L=99.80/0.85=\boxed{117.4\text{ mm}}$

**8. Ice plant and cold storage (ALCO Nos. 40, 45, 41)**

- (a) Given: 20 short tons/day ice, $25\ ^\circ\text{C}$ to $-15\ ^\circ\text{C}$, 12% loss.
- $m=20(907)/(24\times3600)=0.2100\text{ kg/s}$
- $q=4.187(25)+335+2.09(15)=471.0\text{ kJ/kg}$
- $\text{TR}=0.2100(471.0)(1.12)/3.516=\boxed{31.5\text{ TR}}$
- (b) Given: 10 short tons/day ice, $30\ ^\circ\text{C}$ to $-12\ ^\circ\text{C}$, 18% loss, $h_1=1437.23$, $h_2=1736$, $h_3=h_4=366.072\text{ kJ/kg}$.
- $m_{\text{ice}}=10(907)/(24\times3600)=0.1050\text{ kg/s}$
- $q=4.187(30)+335+2.0935(12)=485.7\text{ kJ/kg}$
- $Q_A=0.1050(485.7)(1.18)=60.17\text{ kW}$
- $m_r=60.17/(1437.23-366.072)=0.05617\text{ kg/s}$
- $W_c=0.05617(1736-1437.23)=\boxed{16.78\text{ kW}}$ [^2]
- (c) Given: 11 000 kg fish, $20\ ^\circ\text{C}$ to $-10\ ^\circ\text{C}$ in 11 h, $t_f=-3\ ^\circ\text{C}$, $c_1=0.7$, $c_2=0.3\text{ kcal/(kg}\cdot^\circ\text{C)}$, $L=55.5\text{ kcal/kg}$.
- $q=0.7(23)+55.5+0.3(7)=73.7\text{ kcal/kg}$
- $Q=[11000(73.7)/(11\times3600)](http://4.187)=85.72\text{ kW}$
- $\text{TR}=85.72/3.516=\boxed{24.38\text{ TR}}$

## 4. Traps

- **State labels:** "Entrance of the condenser" is $h_2$; "entrance of the compressor" is $h_1$.
- **1 TR = 3.516 kW** (12 000 Btu/h, 211 kJ/min).
- **Short ton of ice:** 907 kg (2000 lb), not 1000 kg.
- **Carnot temperatures:** Add 273 on ALCO problems; never mix 273 and 273.15 in one item. "Heat rejected" is $Q_H$, not $Q_L$.
- **$\Delta t$ in °F:** Multiply by 5/9 only; no 32 offset.
- **Conversions:** 1 hp = 0.746 kW; 42.42 Btu/min = 1 hp; 1 gal = 3.785 L; 1 kcal = 4.187 kJ.
- **Efficiency chains:** Apply each efficiency once, in the stated direction.
- **Displacement units:** With $N$ in rpm, $V_D$ is $\text{m}^3/\text{min}$. Convert kg/h before multiplying by $v_1$.
- **Default clearance:** Assume $c=5\%$ when omitted on ALCO items.
- **Subcooling vs. superheating:** Subcooling leaves compressor work per kg unchanged; superheating raises it.
- **Refrigerants:** ALCO uses R-12, ammonia, and R-22. Modern texts replace R-12 with R-134a; formulas stay the same.

[^1]: ALCO No. 9 prints $m_w=4.187\text{ kg/s}$ (repeating $c_p$). Correct value is $4.199\text{ kg/s}$ (4.2 L/s, choice C).

[^2]: Full $m_r=0.056172\text{ kg/s}$ gives $16.78\text{ kW}$; ALCO rounds $m_r=0.0562\text{ kg/s}$ for $16.79\text{ kW}$ (both choice B).
