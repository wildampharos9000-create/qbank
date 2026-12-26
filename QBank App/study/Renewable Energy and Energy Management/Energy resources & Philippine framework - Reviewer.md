---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Energy resources & Philippine framework"
drill: re-energy-resources-and-philippine
board-subject: PIPE
tags:
  - renewable-energy-and-energy-management
  - energy-resources-and-philippine-framework
  - reviewer
---
# Energy resources & Philippine framework - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish primary, secondary, final, and useful energy; convert SI/fuel units ($\text{kWh}$, $\text{GJ}$, $\text{toe}$, $\text{BOE}$, $\text{Btu}$) and separate $\text{kWh}_{\text{th}}$ from $\text{kWh}_{\text{e}}$.
> - Map EPIRA (RA 9136) unbundled sectors and DOE, ERC, NGCP, TransCo, IEMOP/WESM, NREB, and NPC-SPUG roles.
> - Apply RA 9513 mechanisms (FIT/GEAP, RPS/REM, GEOP, Net Metering), Sec. 15 incentives, 2022 circulars, and NREP 2020-2040 targets.
> - Classify RA 11285 Designated Establishments (2019 vs. 2024 DC2023-12-0037) and CECO/CEM/CEA, MEP, and PELP duties.
> - Compute $\text{CF}$, $\text{AF}$, $\text{EFLH}$, and equal-energy capacity ratios.
> - Solve $\text{LCOE}$ via $\text{CRF}$, weighted grid emission factors, displaced $\text{CO}_2$, $\text{EPBT}$, and $\text{EROI}$.

Full treatment, derivations, and expanded steps: [[Energy resources & Philippine framework]].

## 1. Terms

- **Energy chain:** Primary energy sits in raw resources (coal, oil, gas, uranium, hydro head, wind, solar, geothermal, biomass). Secondary energy is a converted carrier (busbar electricity, diesel, gasoline, steam). Final energy reaches the customer meter after T&D losses; useful energy is end-use service (shaft work, cooling, light). Electricity is always secondary.
- **Thermal vs. electrical accounting (IEA):** A $36\%$ coal plant consumes $1/0.36=2.78\ \text{kWh}_{\text{th}}$ per $\text{kWh}_{\text{e}}$. IEA physical content assigns $1{:}1$ equivalence to hydro, wind, and solar PV, $10\%$ to geothermal electricity, and $33\%$ to nuclear when heat input is unreported.
- **Resource classes:** Renewable (solar, wind, hydro, geothermal, ocean, biomass) vs. non-renewable (coal, oil, gas, uranium); conventional (fossil, large hydro, nuclear) vs. non-conventional (solar, wind, ocean, modern bioenergy). Large hydro is renewable and conventional; nuclear is non-renewable and conventional.

![[re-fw-01-energy-conversion-chain.webp|420]]
*Energy accounting chain: 36% net coal plant versus direct renewable generator.*

- **EPIRA (RA 9136, 2001) sectors:** Generation (competitive, not a public utility under Sec. 6; IPPs sell via PSAs or WESM) and Supply (competitive for contestable/GEOP users via RES) are open. Transmission (TransCo owns assets; NGCP runs the $60\ \text{Hz}$ grid) and Distribution (Meralco, private DUs, ECs) remain regulated monopolies.
- **Institutions & statutes:** **DOE** (RA 7638, 1992) sets PEP, NREP, RPS, and DE rules. **ERC** (RA 9136, Sec. 38) regulates tariffs, FIT, Net Metering, GEOP, and Grid/Distribution Codes. **PEMC** governs and **IEMOP** runs the 5-minute **WESM** and **REM**. **NREB** (RA 9513, Sec. 27) advises on FIT, RPS, and NREP. **NPC-SPUG** (Sec. 70) runs off-grid missionary plants via UC-ME. **RA 9367** (2006) mandates E10 gasoline and CME biodiesel (B2 scaling to B3 to B5).

![[re-fw-02-ph-power-sector-architecture.webp|420]]
*Philippine power sector architecture under EPIRA (RA 9136).*

- **RA 9513 (Renewable Energy Act of 2008):**
  - **FIT (Sec. 7) & GEAP:** Fixed 20-yr utility RE rate funded by **FIT-All**; new utility procurement uses competitive **GEAP** bids below ERC GEAR caps.
  - **RPS & REM (Secs. 6, 8):** Mandates DUs, RES, and directly connected users to meet RE shares via RECs ($1\ \text{REC}=1\ \text{MWh}$) in REM. **DC2022-09-0030** raised the on-grid increment from $1.0\%$ to **$2.52\%/\text{yr}$** (2023 onward).
  - **GEOP (Sec. 9):** End-users with 12-month average peak demand **$\ge 100\ \text{kW}$** (ERC Res. 08 s. 2021) may buy $100\%$ RE from a licensed RE Supplier.
  - **Net Metering (Sec. 10):** On-site RE **$\le 100\ \text{kW}$** via bi-directional meter; exports earn bill credits (not cash) at the DU **blended generation charge**.
  - **2022 circulars & NREP:** **DC2022-10-0031** grants preferential WESM dispatch to all RE; **DC2022-11-0034** allows **$100\%$ foreign equity** in solar, wind, hydro, and ocean projects. **NREP 2020-2040** targets **$35\%$ RE by 2030** and **$50\%$ by 2040**.

![[re-fw-03-ra9513-mechanisms-nrep.webp|420]]
*RA 9513 mechanisms by scale (left) and NREP 2020-2040 RE share targets (right).*

- **RA 9513 incentives (Sec. 15):** $7$-yr ITH; $10\%$ corporate tax post-ITH; $10$-yr duty-free imports; $1.5\%$ realty tax cap on net book value; $7$-yr NOLCO (first $3$ yrs); $0\%$ VAT on RE sales/local supplies; $2\times$ accelerated depreciation (if no ITH); tax-exempt carbon credits; $50\%$ UC-ME missionary cash incentive.
- **RA 11285 (EEC Act, 2019):** Classifies Designated Establishments by prior-year electricity plus fuel ($\text{kWh}_{\text{equiv}}/\text{yr}$). **MEP/MEED** (Sec. 14) sets mandatory efficiency floors; **PELP** requires star-rating labels; **GEMP** mandates $\ge 10\%$ government savings.

| Class | RA 11285 (2019) | Industrial DC2023-12-0037 (2024) | Officer & Duties |
|---|---|---|---|
| Below DE | $100\text{k}$ to $499{,}999$ | $\le 50{,}000\ \text{kWh/yr}$ | Voluntary/simplified report |
| Type 1 DE | $500\text{k}$ to $4\text{M}$ | $50{,}001$ to $1{,}000{,}000$ | **CECO**; annual reports; 3-yr audit |
| Type 2 DE | $>4\text{M}$ | $1{,}000{,}001$ to $8{,}000{,}000$ | **CEM**; ISO 50001 EnMS; 3-yr audit |
| Type 3 DE | *(None)* | $>8{,}000{,}000\ \text{kWh/yr}$ | Dedicated **CEM**; ISO 50001; **CEA** audit |

- **Capacity vs. availability:** $\text{CF}$ compares actual output to continuous rated output; $\text{AF}$ measures hardware readiness. Typical Philippine $\text{CF}$: geothermal $75\%$ to $90\%$, coal $65\%$ to $80\%$, CCGT $55\%$ to $75\%$, hydro $35\%$ to $55\%$, wind $25\%$ to $38\%$, solar PV $16\%$ to $21\%$.
- **Grid mix & LCA:** **DOE 2025 Luzon mix:** coal $56.9\%$, gas $24.2\%$, oil $0.2\%$, RE $18.7\%$ (hydro $7.9\%$, geothermal $4.8\%$, solar $4.1\%$, wind $1.2\%$, biomass $0.7\%$). DOE grid emission factors: $0.71$ to $0.72\ \text{tCO}_2\text{e/MWh}$ (Luzon-Visayas), $0.78$ to $0.82$ (Mindanao). **ISO 14040/14044 LCA** phases: Goal & Scope, LCI, LCIA, Interpretation. **IPCC AR5** medians ($\text{gCO}_2\text{e/kWh}$): coal $820$, CCGT $490$, biomass $230$, solar PV $48$, geothermal $38$, hydro $24$, nuclear $12$, onshore wind $11$.

![[re-fw-05-grid-mix-lca-emissions.webp|420]]
*Luzon 2025 generation mix (left) and IPCC AR5 lifecycle GHG medians (right).*

## 2. Formulas

### Energy accounting and statutes
- **Conversions (IEA/SI):** $1\ \text{kWh}=3.6\ \text{MJ}=3{,}412.14\ \text{Btu}$; $1\ \text{MWh}=3.6\ \text{GJ}$; $1\ \text{toe}=41.868\ \text{GJ}=11{,}630\ \text{kWh}_{\text{th}}$; $1\ \text{BOE}=6.118\ \text{GJ}\approx 1{,}700\ \text{kWh}_{\text{th}}$; $1\ \text{Btu}=1.05506\ \text{kJ}$; $1\ \text{quad}=10^{15}\ \text{Btu}=1.055\ \text{EJ}$.
- **Primary thermal input** ($E$ in $\text{GJ}$ or $\text{MWh}$, $\eta_{\text{th}}$ decimal):
  $$E_{\text{prim}}=\frac{E_{\text{elec}}}{\eta_{\text{th}}}$$
- **RA 9513 Net Metering & RPS** ($E$ in $\text{kWh}$, $R$ in $\text{PHP/kWh}$, $1\ \text{REC}=1\ \text{MWh}$):
  $$\text{Bill}_{\text{net}}=(E_{\text{load}}-E_{\text{self}})R_{\text{retail}}-E_{\text{export}}R_{\text{gen}}, \qquad \Delta\text{RECs}=\text{RPS}_{\text{inc}}\times E_{\text{sales,MWh}}$$
- **RA 11285 total site energy** ($E$ in $\text{kWh}_{\text{equiv}}/\text{yr}$, $V_{\text{fuel}}$ in $\text{L}$, $\text{HV}_{\text{fuel}}$ in $\text{MJ/L}$):
  $$E_{\text{total}}=E_{\text{elec}}+\frac{V_{\text{fuel}}\cdot\text{HV}_{\text{fuel}}}{3.6}$$

### Capacity factor, LCOE, and lifecycle metrics
- **CF, AF, EFLH, and sizing ratio** ($T=8{,}760\ \text{h/yr}$, $E$ in $\text{MWh/yr}$, $P$ in $\text{MW}$):
  $$\text{CF}=\frac{E_{\text{actual}}}{P_{\text{rated}}\times 8{,}760}=\frac{P_{\text{avg}}}{P_{\text{rated}}}, \qquad \text{AF}=\frac{t_{\text{avail}}}{T}, \qquad \text{EFLH}=8{,}760\times\text{CF}, \qquad \frac{P_1}{P_2}=\frac{\text{CF}_2}{\text{CF}_1}$$
- **CRF and annualized LCOE** ($\text{CAPEX}$ in $\text{PHP/kW}$, $\text{FOM}$ in $\text{PHP/kW}\cdot\text{yr}$, $\text{VOM}$ in $\text{PHP/kWh}$, $i$ real discount rate, $n$ in $\text{yr}$, $\text{HR}=3.6/\eta_{\text{th}}$ in $\text{MJ/kWh}$, $C_{\text{fuel}}$ in $\text{PHP/MJ}$):
  $$\text{CRF}=\frac{i(1+i)^n}{(1+i)^n-1}, \qquad \text{LCOE}=\frac{\text{CAPEX}\cdot\text{CRF}+\text{FOM}}{8{,}760\cdot\text{CF}}+\text{VOM}+\text{HR}\cdot C_{\text{fuel}}$$

![[re-fw-04-lcoe-sensitivity-cf.webp|420]]
*LCOE sensitivity to capacity factor at an 8% real discount rate.*

- **Grid EF, displaced $\text{CO}_2$, EPBT, and EROI** ($1\ \text{tCO}_2/\text{MWh}=1\ \text{kg CO}_2/\text{kWh}$):
  $$\text{EF}_{\text{grid}}=\sum_k w_k\cdot\text{EF}_k, \qquad m_{\text{CO}_2}=E_{\text{RE}}\times\text{EF}_{\text{grid}}, \qquad \text{EPBT}=\frac{E_{\text{invested}}}{E_{\text{annual}}}, \qquad \text{EROI}=\frac{E_{\text{annual}}\times n}{E_{\text{invested}}}=\frac{n}{\text{EPBT}}$$

## 3. Worked answers

**1. Primary energy: coal vs. hydro.** $E_{\text{elec}}=120.0\ \text{GWh/yr}$, coal $\eta_{\text{coal}}=36\%$, $\text{HHV}=25.0\ \text{GJ/t}$, hydro $\eta_{\text{hydro}}=85\%$.
- $E_{\text{elec}}=120.0\ \text{GWh}\times 1{,}000\ \text{MWh/GWh}\times 3.6\ \text{GJ/MWh}=432{,}000.0\ \text{GJ}$
- $E_{\text{prim,coal}}=432{,}000.0\ \text{GJ}/0.36=\boxed{1{,}200{,}000\ \text{GJ}}$
- $E_{\text{prim,coal,toe}}=1{,}200{,}000.0\ \text{GJ}/(41.868\ \text{GJ/toe})=\boxed{28{,}661.5\ \text{toe}}$
- $m_{\text{coal}}=1{,}200{,}000.0\ \text{GJ}/(25.0\ \text{GJ/t})=\boxed{48{,}000\ \text{t/yr}}$
- $E_{\text{prim,hydro,phys}}=432{,}000.0\ \text{GJ}/0.85=508{,}235.29\ \text{GJ}\implies 508{,}235.29/41.868=\boxed{12{,}139.0\ \text{toe}}$
- $E_{\text{prim,hydro,IEA}}=432{,}000.0\ \text{GJ}/(41.868\ \text{GJ/toe})=\boxed{10{,}318.1\ \text{toe}}$
- $\text{Ratio}=28{,}661.51/10{,}318.14=\boxed{2.78\times}$

**2. RA 9513 Net Metering & RPS.** (a) $60\ \text{kW}$ PV yields $7{,}800\ \text{kWh}$ ($70\%$ self-used, $30\%$ exported); load $11{,}500\ \text{kWh}$; $R_{\text{retail}}=\text{PHP }11.80/\text{kWh}$; $R_{\text{gen}}=\text{PHP }6.20/\text{kWh}$. (b) DU sales $850{,}000\ \text{MWh}$, $\text{RPS}_{\text{inc}}=2.52\%$.
- $E_{\text{self}}=0.70\times 7{,}800\ \text{kWh}=5{,}460.0\ \text{kWh}$
- $E_{\text{export}}=7{,}800-5{,}460.0=2{,}340.0\ \text{kWh}$
- $E_{\text{import}}=11{,}500-5{,}460.0=6{,}040.0\ \text{kWh}$
- $\text{Bill}_{\text{no PV}}=11{,}500\ \text{kWh}\times\text{PHP }11.80/\text{kWh}=\text{PHP }135{,}700.00$
- $\text{Bill}_{\text{net}}=(6{,}040.0)(\text{PHP }11.80)-(2{,}340.0)(\text{PHP }6.20)=\boxed{\text{PHP }56{,}764.00}$
- $\text{Savings}=\text{PHP }135{,}700.00-\text{PHP }56{,}764.00=\boxed{\text{PHP }78{,}936.00}$
- $\Delta\text{RECs}=0.0252\times 850{,}000\ \text{MWh}\times(1\ \text{REC/MWh})=\boxed{21{,}420\ \text{RECs}}$

**3. RA 11285 DE classification.** $E_{\text{elec}}=720{,}000\ \text{kWh/yr}$, diesel $48{,}000\ \text{L/yr}$ at $\text{HV}=38.6\ \text{MJ/L}$.
- $E_{\text{fuel}}=(48{,}000\ \text{L}\times 38.6\ \text{MJ/L})/(3.6\ \text{MJ/kWh})=514{,}666.67\ \text{kWh}_{\text{equiv}}$
- $E_{\text{total}}=720{,}000+514{,}666.67=\boxed{1{,}234{,}667\ \text{kWh}_{\text{equiv}}/\text{yr}}$
- 2019 ($500\text{k}$ to $4\text{M}$): $\boxed{\text{Type 1 DE (CECO)}}$
- 2024 DC2023-12-0037 ($1\text{M}$ to $8\text{M}$): $\boxed{\text{Type 2 DE (CEM)}}$

**4. Equivalent capacity for $150.0\ \text{GWh/yr}$.** $\text{CF}_{\text{PV}}=18\%$, $\text{CF}_{\text{geo}}=85\%$, $T=8{,}760\ \text{h/yr}$.
- $\text{EFLH}_{\text{PV}}=8{,}760\ \text{h/yr}\times 0.18=\boxed{1{,}576.8\ \text{h/yr}}$
- $P_{\text{PV}}=150{,}000\ \text{MWh/yr}/(1{,}576.8\ \text{h/yr})=\boxed{95.13\ \text{MW}}$
- $\text{EFLH}_{\text{geo}}=8{,}760\ \text{h/yr}\times 0.85=\boxed{7{,}446.0\ \text{h/yr}}$
- $P_{\text{geo}}=150{,}000\ \text{MWh/yr}/(7{,}446.0\ \text{h/yr})=\boxed{20.15\ \text{MW}}$
- $P_{\text{PV}}/P_{\text{geo}}=0.85/0.18=\boxed{4.72\times}$

**5. LCOE at $i=8\%$: PV vs. diesel.** PV: $\text{CAPEX}=\text{PHP }48{,}000/\text{kW}$, $\text{FOM}=\text{PHP }750/(\text{kW}\cdot\text{yr})$, $\text{VOM}=0$, $n=25\ \text{yr}$, $\text{CF}=19\%$. Diesel: $\text{CAPEX}=\text{PHP }55{,}000/\text{kW}$, $\text{FOM}=\text{PHP }1{,}500/(\text{kW}\cdot\text{yr})$, $\text{VOM}=\text{PHP }0.65/\text{kWh}$, $n=20\ \text{yr}$, $\text{CF}=50\%$, $\text{HR}=9.5\ \text{MJ/kWh}$, diesel $\text{PHP }58.00/\text{L}$ at $38.6\ \text{MJ/L}$.
- $\text{CRF}_{\text{PV}}=\frac{0.08(1.08)^{25}}{(1.08)^{25}-1}=0.093679\ \text{yr}^{-1}$
- $E_{\text{ann,PV}}=8{,}760\ \text{h/yr}\times 0.19=1{,}664.4\ \text{kWh}/(\text{kW}\cdot\text{yr})$
- $\text{LCOE}_{\text{PV}}=\frac{48{,}000(0.093679)+750}{1{,}664.4}=2.702+0.451=\boxed{\text{PHP }3.15/\text{kWh}}$
- $\text{CRF}_{\text{d}}=\frac{0.08(1.08)^{20}}{(1.08)^{20}-1}=0.101852\ \text{yr}^{-1}$
- $E_{\text{ann,d}}=8{,}760\ \text{h/yr}\times 0.50=4{,}380.0\ \text{kWh}/(\text{kW}\cdot\text{yr})$
- $\text{Fuel/kWh}=9.5\ \text{MJ/kWh}\times(\text{PHP }58.00/38.6\ \text{MJ})=\text{PHP }14.275/\text{kWh}$
- $\text{LCOE}_{\text{d}}=\frac{55{,}000(0.101852)+1{,}500}{4{,}380.0}+0.650+14.275=\boxed{\text{PHP }16.55/\text{kWh}}$ ($86.3\%$ fuel)

**6. Grid EF, displaced $\text{CO}_2$, EPBT, EROI.** Mix ($\text{tCO}_2/\text{MWh}$): coal $57\%$ ($0.950$), gas $24\%$ ($0.420$), geothermal $5\%$ ($0.038$), hydro/solar/wind $14\%$ ($0$). New $25\ \text{MW}$ PV ($\text{CF}=19\%$, $n=25\ \text{yr}$, embodied $2.2\ \text{MWh/kW}$).
- $\text{EF}_{\text{grid}}=(0.57)(0.950)+(0.24)(0.420)+(0.05)(0.038)+(0.14)(0)=\boxed{0.6442\ \text{tCO}_2/\text{MWh}}$
- $E_{\text{annual}}=25\ \text{MW}\times 8{,}760\ \text{h/yr}\times 0.19=41{,}610.0\ \text{MWh/yr}$
- $m_{\text{CO}_2}=41{,}610.0\ \text{MWh/yr}\times 0.6442\ \text{tCO}_2/\text{MWh}=\boxed{26{,}805\ \text{tCO}_2/\text{yr}}$
- $E_{\text{invested}}=25{,}000\ \text{kW}\times 2.2\ \text{MWh/kW}=55{,}000.0\ \text{MWh}$
- $\text{EPBT}=55{,}000.0\ \text{MWh}/(41{,}610.0\ \text{MWh/yr})=\boxed{1.32\ \text{yr}}$
- $\text{EROI}=25\ \text{yr}/1.3218\ \text{yr}=\boxed{18.91}$

## 4. Traps

1. **Electricity as primary energy:** Electricity is always secondary; primary energy is the raw fuel, head, wind, or irradiance.
2. **Mixing $\text{kWh}_{\text{th}}$ and $\text{kWh}_{\text{e}}$:** $1\ \text{toe}=11{,}630\ \text{kWh}_{\text{th}}$ is thermal; multiply by plant efficiency ($\approx 35\%$ to $40\%$) for electrical output.
3. **Generation as public utility:** EPIRA Sec. 6 makes generation competitive; only transmission and distribution are franchise monopolies.
4. **FIT vs. Net Metering:** FIT pays a 20-yr utility rate via FIT-All; rooftop PV ($\le 100\ \text{kW}$) earns Net Metering credits at the DU blended generation rate, not retail.
5. **Two $100\ \text{kW}$ limits:** Net Metering caps installed RE at $\le 100\ \text{kW}$; GEOP sets a peak demand floor of $\ge 100\ \text{kW}$.
6. **Old $1.0\%$ RPS increment:** DOE DC2022-09-0030 raised the annual on-grid increment to $2.52\%$ starting 2023.
7. **Omitting fuel in DE totals:** Sum electricity plus all fuels via $1\ \text{kWh}=3.6\ \text{MJ}$ ($1\ \text{L}$ diesel $\approx 10.7\ \text{kWh}_{\text{equiv}}$).
8. **2019 vs. 2024 DE tables:** $1.2\ \text{GWh/yr}$ is Type 1 (CECO) under 2019 RA 11285, but Type 2 (CEM) under 2024 DC2023-12-0037.
9. **RA 11285 vs. RA 8495:** RA 11285 uses annual energy ($\text{kWh/yr}$); RA 8495 staffs plants by installed power ($\text{kW}$ or $\text{hp}$).
10. **AF vs. CF:** Solar PV can have $99\%$ hardware availability yet $19\%$ capacity factor due to night and clouds.
11. **CAPEX/$n$ instead of $\text{CRF}$:** Ignoring $i$ understates renewable LCOE ($\text{CRF}=0.0937$ vs. $1/25=0.0400$ at $8\%$, $25\ \text{yr}$).
12. **Zero lifecycle emissions:** Stack emissions are zero, but IPCC AR5 medians are $48\ \text{gCO}_2\text{e/kWh}$ (solar PV) and $11\ \text{gCO}_2\text{e/kWh}$ (wind).
