---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
topic: "Chemistry"
drill: chem-water-and-environmental-chemistry
board-subject: MESL
tags:
  - chemistry-for-engineers
  - reviewer
  - water-chemistry
  - environmental-chemistry
---

# Water and Environmental Chemistry - Reviewer

> [!abstract] What this lesson asks for
> - Partition water hardness into temporary (CH) and permanent (NCH) fractions in $\text{mg/L as CaCO}_3$.
> - Size lime-soda doses, sodium-zeolite cycles, boiler blowdown rates, and oxygen scavengers.
> - Compute $\text{BOD}_5$, ultimate BOD ($L_0$), and Streeter-Phelps critical oxygen deficit ($D_c$, $\text{DO}_{\min}$).
> - Distinguish aeration from deaeration, $\text{BOD}_5$ from $\text{COD}$, and smog $\text{O}_3$ from stratospheric $\text{O}_3$.
> - Compute wet-limestone $\text{SO}_2$ scrubbing loads, gypsum output, and $\text{CO}_2\text{e}$ footprints.
> - Recall core RA 8749 limits and hazardous waste terms.

Full treatment: [[Water and Environmental Chemistry]].

## 1. Terms

- **Turbidity:** Cloudiness from suspended clay, silt, and organics ($\text{NTU}$); removed by clarification and filtration.
- **Salinity and salimeter:** Total dissolved salts (chiefly $\text{NaCl}$), measured in $\text{mg/L}$, $\text{ppm}$, or $\text{ppt}$ via a salimeter hydrometer ($0\text{–}100\%$ of $26.4\%\text{ w/w}$ brine).
- **Chloride index ($\text{Cl}^-$):** High river $\text{Cl}^-$ flags sewage or industrial pollution because it does not biodegrade.
- **Acidity and alkalinity:** Acidity reflects $\text{H}^+$, mineral acids, or $\text{CO}_2$. Alkalinity reflects $\text{HCO}_3^-$, $\text{CO}_3^{2-}$, and $\text{OH}^-$ ($P$ to $\text{pH} \approx 8.3$; total $M$ to $\text{pH} \approx 4.5$).
- **TDS:** Dissolved salts and small organics left after filtration and evaporation at $180\ ^\circ\text{C}$.
- **Water hardness ($\text{TH}$):** Dissolved multivalent cations ($\text{Ca}^{2+}$, $\text{Mg}^{2+}$) in $\text{mg/L as CaCO}_3$: soft $0\text{–}60$, moderately hard $60\text{–}120$, hard $120\text{–}180$, very hard $>180$.
- **CH vs. NCH:** Temporary carbonate hardness ($\text{Ca(HCO}_3)_2$, $\text{Mg(HCO}_3)_2$) precipitates on boiling; permanent non-carbonate hardness ($\text{CaSO}_4$, $\text{MgSO}_4$, $\text{CaCl}_2$, $\text{MgCl}_2$) does not.
- **Lime-soda softening:** $\text{Ca(OH)}_2$ removes $\text{CO}_2$, bicarbonates, and $\text{Mg}^{2+}$; $\text{Na}_2\text{CO}_3$ precipitates calcium NCH.
- **Sodium-zeolite exchange:** Swaps $\text{Ca}^{2+}/\text{Mg}^{2+}$ for $\text{Na}^+$ (regenerated with $8\text{–}12\%$ $\text{NaCl}$ brine); drops hardness below $2\text{ mg/L}$ without lowering TDS.
- **Demineralization and RO:** Two-bed resin ($\text{H}^+$ + $\text{OH}^-$) removes all ions. RO applies $\Delta P > \Pi$ across a membrane, rejecting $95\text{–}99\%$ of ions and silica.
- **Aeration vs. deaeration:** Aeration strips $\text{CO}_2/\text{H}_2\text{S}$ from raw water while adding $\text{O}_2$. Thermal deaeration heats feedwater to cut $\text{O}_2 \le 7\text{ ppb}$.
- **Boiler failures:** *Foaming* is surface froth (high TDS, oil, alkalinity); *priming* carries water slugs into steam; *caustic embrittlement* is intergranular SCC from concentrated $\text{NaOH}$.
- **DO and deficit ($D$):** Dissolved $\text{O}_2$ ($\text{DO}_{\text{sat}} \approx 9.09\text{ mg/L}$ at $20\ ^\circ\text{C}$, $7.56\text{ mg/L}$ at $30\ ^\circ\text{C}$); deficit $D = \text{DO}_{\text{sat}} - \text{DO}$.
- **$\text{BOD}_5$ vs. $\text{COD}$:** $\text{BOD}_5$ measures biodegradable organics ($5\text{ d}$, $20\ ^\circ\text{C}$, dark). $\text{COD}$ uses boiling $\text{K}_2\text{Cr}_2\text{O}_7/\text{H}_2\text{SO}_4$ ($2\text{ h}$) for biodegradable and most recalcitrant organics ($\text{COD} \ge \text{BOD}_5$).
- **Biosolids and leachate:** Biosolids are stabilized biological treatment solids. Leachate is polluted liquid percolating through landfill waste.
- **Dry air:** $78.08\%\ \text{N}_2$, $20.95\%\ \text{O}_2$, $0.93\%\ \text{Ar}$, $0.04\%\ \text{CO}_2$ by volume.
- **Smog vs. acid rain:** Smog is ground-level $\text{O}_3+\text{PAN}$ ($\text{NO}_x+\text{VOC}+h\nu$). Acid rain ($\text{pH}<5.0$) is weak $\text{H}_2\text{SO}_4$, $\text{HNO}_3$, and $\text{HCl}$.
- **RA 8749 (1999):** Caps ambient $\text{PM}_{10}$ ($150\ \mu\text{g/Ncm}$, $24\text{ h}$), $\text{O}_3$ ($140\ \mu\text{g/Ncm}$, $1\text{ h}$), boiler $\text{SO}_2$ ($1.5\text{ g/Ncm}$ existing, $0.7\text{ g/Ncm}$ new), and bans toxic incineration (Sec. 20).
- **Mycotoxins:** Poisonous chemicals (e.g., aflatoxins) produced by molds on damp biomass or feed.

![[chem-8-01-water-hardness-types.png|420]]
*Ion equivalence balance, CH/NCH partition, and USGS hardness scale.*

## 2. Formulas

**$\text{CaCO}_3$ equivalents and hardness** ($EW_{\text{CaCO}_3}=50.045\text{ g/eq}$, board rounding $50$): $$\text{meq/L}=\frac{C_{\text{ion}}}{M/z},\quad C_{\text{as CaCO}_3}=(\text{meq/L})\times50.045$$ $$\text{TH}=\text{Ca}^{2+}+\text{Mg}^{2+},\quad \text{CH}=\min(\text{TH},\text{Alk}),\quad \text{NCH}=\max(0,\text{TH}-\text{CH})$$ Factors to $\text{CaCO}_3$: $\text{Ca}^{2+}=2.497$, $\text{Mg}^{2+}=4.118$, $\text{HCO}_3^-=0.820$, $\text{CO}_2=2.274$.

**Lime-soda and fouling** ($EW$: $\text{Ca(OH)}_2=37.047$, $\text{Na}_2\text{CO}3=52.995$, $\text{CO}2=22.005\text{ mg/meq}$; divide by purity for commercial mass): $$\text{Lime}=[\text{CO}2]+[\text{Alk}]+[\text{Mg}^{2+}],\quad \text{Soda}=[\text{NCH}],\quad \frac{1}{U{\text{fouled}}}=\frac{1}{U{\text{clean}}}+\frac{\delta{\text{scale}}}{k_{\text{scale}}}$$

**Boiler blowdown and scavengers** ($S,B,F$ in $\text{kg/h}$; $C_F,C_B$ in $\text{mg/L}$; $C_S=0$): $$\text{COC}=\frac{C_B}{C_F}=\frac{F}{B},\quad \%B=\frac{C_F}{C_B}\times100\%,\quad B=S\frac{C_F}{C_B-C_F},\quad F=S+B$$ Scavengers: $\text{Na}_2\text{SO}_3$ uses $7.878\text{ mg/mg O}_2$ (adds TDS); $\text{N}_2\text{H}_4$ uses $1.00\text{ mg/mg O}_2$ (zero TDS).

![[chem-8-02-water-treatment-train.png|420]]
*Boiler feedwater treatment train and steam-coil $U$ drop with scale thickness.*

**BOD and Streeter-Phelps** ($P=V_{\text{sample}}/300\text{ mL}$; base-$e$ $k_d,k_r$ in $\text{d}^{-1}$, $k_e=2.3026,k_{10}$; $x_c=vt_c$): $$\text{BOD}_5=\frac{(\text{DO}_i-\text{DO}_f)-(B_i-B_f)(1-P)}{P},\quad L_0=\frac{\text{BOD}5}{1-e^{-5k_d}}$$ $$t_c=\frac{1}{k_r-k_d}\ln!\left[\frac{k_r}{k_d}\left(1-\frac{D_0(k_r-k_d)}{k_d L_0}\right)\right],\quad D_c=\frac{k_d L_0}{k_r}e^{-k_d t_c},\quad \text{DO}{\min}=\text{DO}_{\text{sat}}-D_c$$

![[chem-8-03-do-sag-curve.png|420]]
*Streeter-Phelps DO sag curve showing $D_0$, critical deficit $D_c$ at $t_c$, and recovery.*

**Flue-gas $\text{SO}_2$ scrubbing and $\text{CO}_2\text{e}$** ($\text{GWP}_{100}$: $\text{CO}_2=1$, $\text{CH}_4=28$, $\text{N}_2\text{O}=273$): $$\text{SO}_2+\text{CaCO}_3+\tfrac{1}{2}\text{O}_2+2\text{H}_2\text{O}\to\text{CaSO}_4\cdot2\text{H}_2\text{O}+\text{CO}_2,\quad \text{CO}_2\text{e}=\sum_i m_i,\text{GWP}_{100,i}$$

![[chem-8-04-atmospheric-chemistry-layers.png|420]]
*Tropospheric vs. stratospheric chemistry, dry air, and $\text{GWP}_{100}$ potency.*

## 3. Worked answers

**1. Hardness ($\text{mg/L as CaCO}_3$).** Given: $\text{Ca}^{2+}=64.0$, $\text{Mg}^{2+}=19.2$, $\text{HCO}_3^-=183.0\text{ mg/L}$.

- $\text{Ca}^{2+}=(64.0/20.039)(50.045)=159.83\text{ mg/L}$
- $\text{Mg}^{2+}=(19.2/12.152)(50.045)=79.07\text{ mg/L}$
- $\text{TH}=159.83+79.07=238.90\text{ mg/L}$; $\text{Alk}=(183.0/61.017)(50.045)=150.09\text{ mg/L}$
- $\text{CH}=\boxed{150.1\text{ mg/L as CaCO}_3}$, $\text{NCH}=238.90-150.09=\boxed{88.8\text{ mg/L as CaCO}_3}$

**2. Lime-soda.** Given: $Q=2{,}400\text{ m}^3/\text{d}$; $\text{CO}_2=22.0$, $\text{Ca}^{2+}=80.0$, $\text{Mg}^{2+}=24.3$, $\text{HCO}_3^-=244.0\text{ mg/L}$; $90\%$ lime, $98\%$ soda.

- $[\text{CO}_2]=0.9998$, $[\text{Ca}^{2+}]=3.9922$, $[\text{Mg}^{2+}]=1.9997$, $[\text{Alk}]=3.9989$, $\text{TH}=5.9919\text{ meq/L}$
- $\text{Lime}=(0.9998+3.9989+1.9997)(37.047)(2.40)/0.90=\boxed{691.4\text{ kg/d}}$
- $\text{Soda}=(5.9919-3.9989)(52.995)(2.40)/0.98=\boxed{258.7\text{ kg/d}}$

**3. Na-zeolite.** Given: $Q=15.0\text{ m}^3/\text{h}$, $\text{TH}=0.250\text{ kg/m}^3$, $V_{\text{resin}}=2.40\text{ m}^3$, cap $45.0\text{ kg/m}^3$, salt $120\text{ kg/m}^3$, $10\%$ brine ($\rho=1.07\text{ kg/L}$).

- $C_{\text{cycle}}=2.40\times45.0=\boxed{108.0\text{ kg CaCO}_3}$
- $V_{\text{water}}=108.0/0.250=\boxed{432.0\text{ m}^3}$, $t_{\text{run}}=432.0/15.0=\boxed{28.8\text{ h}}$
- $m_{\text{NaCl}}=2.40\times120=\boxed{288.0\text{ kg}}$, $V_{\text{brine}}=(288.0/0.10)/1.07=\boxed{2{,}692\text{ L}}$

**4. Blowdown and $\text{Na}_2\text{SO}_3$.** Given: $S=20{,}000\text{ kg/h}$, $C_F=180$, $C_B=2{,}400\text{ mg/L}$, $\text{O}_2=0.050\text{ mg/L}$, $10\%$ excess.

- $\text{COC}=2{,}400/180=\boxed{13.33}$, $\%B=(180/2{,}400)(100\%)=\boxed{7.50\%}$
- $B=20{,}000(180/2{,}220)=\boxed{1{,}621.6\text{ kg/h}}$, $F=20{,}000+1{,}621.6=\boxed{21{,}621.6\text{ kg/h}}$
- $\dot{m}_{\text{O}_2}=21{,}621.6(0.050\times10^{-6})=1.0811\text{ g/h}$
- $\dot{m}_{\text{Na}_2\text{SO}_3}=1.0811(7.878)(1.10)=\boxed{9.37\text{ g/h}}$

**5. Seeded $\text{BOD}_5$.** Given: $V_s=6.0\text{ mL}$ in $300\text{ mL}$, $\text{DO}_i=8.60$, $\text{DO}_f=3.80$, $B_i=8.80$, $B_f=8.10\text{ mg/L}$, $k_d=0.23\text{ d}^{-1}$.

- $P=6.0/300=\boxed{0.0200}$
- $\text{BOD}_5=[(8.60-3.80)-(8.80-8.10)(0.9800)]/0.0200=\boxed{205.7\text{ mg/L}}$
- $L_0=205.70/(1-e^{-1.15})=\boxed{301.0\text{ mg/L}}$

**6. Streeter-Phelps.** Given: $Q_w=0.30$, $\text{BOD}_{5,w}=110$, $\text{DO}_w=2.0$; $Q_r=2.20\text{ m}^3/\text{s}$, $\text{BOD}_{5,r}=2.0$, $\text{DO}_r=8.5\text{ mg/L}$, $v=0.40\text{ m/s}$, $\text{DO}_{\text{sat}}=9.09\text{ mg/L}$, $k_d=0.25$, $k_r=0.55\text{ d}^{-1}$.

- $\text{DO}_0=7.720\text{ mg/L}$, $D_0=1.370\text{ mg/L}$, $\text{BOD}_{5,0}=14.960\text{ mg/L}$, $L_0=20.967\text{ mg/L}$
- $t_c=\frac{1}{0.30}\ln[2.20(1-1.370(0.30)/(0.25\times20.967))]=\boxed{2.36\text{ d}}$
- $x_c=0.40(2.356)(86.4)=\boxed{81.4\text{ km}}$
- $D_c=(0.25\times20.967/0.55)e^{-0.25\times2.356}=\boxed{5.29\text{ mg/L}}$, $\text{DO}_{\min}=9.09-5.288=\boxed{3.80\text{ mg/L}}$

**7. FGD and $\text{CO}_2\text{e}$.** Given: $5{,}000\text{ kg/h}$ coal ($2.4\%$ S, $95\%$ oxidized), $92\%$ capture, $12{,}800\text{ kg/h}$ $\text{CO}_2$, $1.2\text{ kg/h}$ $\text{CH}_4$, $0.18\text{ kg/h}$ $\text{N}_2\text{O}$.

- $\dot{n}_{\text{SO}_2,\text{in}}=114.00/32.065=3.5553\text{ kmol/h}$
- $\dot{m}_{\text{SO}_2,\text{in}}=3.5553(64.064)=\boxed{227.8\text{ kg/h}}$, $\dot{m}_{\text{SO}_2,\text{out}}=227.77(0.08)=\boxed{18.2\text{ kg/h}}$
- $\dot{n}_{\text{cap}}=3.2709\text{ kmol/h}$; $\text{CaCO}_3=\boxed{327.4\text{ kg/h}}$, gypsum$=\boxed{563.2\text{ kg/h}}$
- $\text{CO}_2\text{e}=12{,}800+3.2709(44.010)+1.2(28)+0.18(273)=\boxed{13{,}027\text{ kg CO}_2\text{e/h}}$

## 4. Traps

1. **Monovalent ions as hardness:** $\text{Na}^+$ and $\text{K}^+$ are not hardness.
2. **Boiling NCH:** Boiling removes CH only, never sulfates or chlorides.
3. **Turbidity vs. TDS:** Turbidity is suspended solids; TDS is dissolved ions.
4. **Zeolite and TDS:** Na-zeolite cuts hardness, not TDS.
5. **Aeration vs. deaeration:** Aeration adds $\text{O}_2$; boiler feedwater needs thermal deaeration plus scavengers.
6. **Scaled coil $U$:** Fouling pushes $U$ to the lower end of published ranges.
7. **Corrosive-tank coils:** Route steam coils through the top, not the wall.
8. **Blowdown ratio:** $B=S\cdot C_F/(C_B-C_F)$, not $S(C_F/C_B)$.
9. **Sulfite factor of 2:** $2\text{Na}_2\text{SO}_3+\text{O}_2$ needs $7.88\text{ mg/mg O}_2$, not $3.94$.
10. **Chemical purity:** Divide pure mass by purity, never multiply.
11. **BOD base and $L_0$:** Use $L_0$ in Streeter-Phelps and base-$e$ $k$ ($k_e=2.3026,k_{10}$).
12. **Seeded blank factor:** Multiply $(B_i-B_f)$ by $(1-P)$.
13. **COD vs. $\text{BOD}_5$:** $\text{COD}\ge\text{BOD}_5$ always.
14. **$\text{H}_2\text{S}$ vs. $\text{SO}_2$ and gypsum:** Acid plants emit $\text{SO}_2/\text{SO}_3$; decay emits $\text{H}_2\text{S}$. Gypsum is $172.17\text{ g/mol}$, not $136.14$.
15. **Ozone layer vs. smog:** Ground-level $\text{O}_3$ is smog; stratospheric $\text{O}_3$ blocks UV.
