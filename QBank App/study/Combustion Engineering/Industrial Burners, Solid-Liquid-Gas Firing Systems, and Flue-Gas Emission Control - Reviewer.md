---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Combustion Engineering
topic: "Combustion & flue gas analysis"
drill: comb-industrial-burners-solid-liquid-gas
board-subject: PIPE
tags:
  - combustion-engineering
  - pipe
  - reviewer
---

# Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control - Reviewer

> [!abstract] What this lesson asks for
> - Burner rating, turndown ratio, and heavy oil preheater steam flow
> - Oil grades (1 to 6), atomizing viscosity, and oil atomizer types
> - Premix vs. nozzle-mix gas burners, flashback vs. blow-off, orifice sizing, and Wobbe Index
> - Stokers, pulverized coal (mills, HGI, layouts), cyclone, and BFB/CFB boilers
> - Excess-air bands, cross-limiting control, and NFPA 85 BMS interlocks
> - $\text{NO}_x$ (SCR/SNCR), ESP (Deutsch-Anderson), wet limestone FGD, and RA 8749 limits

Full treatment, derivations, and every worked step: [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]].

## 1. Terms

- **Flame stabilization:** Swirl **air registers**, a **bluff-body diffuser**, and a diverging **refractory quarl** form an **internal recirculation zone** that pulls hot gas back to ignite incoming fuel.
- **Turndown ratio ($\text{TDR}$):** Maximum continuous firing rate divided by minimum stable firing rate.

![[ce-burn-01-industrial-burner-anatomy.webp|420]]
*Dual-fuel burner cross-section with swirl registers, diffuser, quarl, ignitor, scanner, and recirculation zone.*

- **Fuel-oil atomization:** Breaks oil into $50$ to $150\ \mu\text{m}$ droplets at $15$ to $30\text{ cSt}$ ($75$ to $150\text{ SSU}$). Grades 1, 2, and 4 need no preheat; Grade 5 needs moderate preheat; **Grade 6 (Bunker C)** needs $40$ to $60\ ^\circ\text{C}$ for pumping and **$100$ to $130\ ^\circ\text{C}$** for atomization.
- **Oil atomizers:** **Pressure-jet** ($0.7$ to $2.0\text{ MPa}$; simplex $\sim 3:1$, return-flow $\sim 6:1$); **twin-fluid** ($0.5$ to $1.0\text{ MPa}$ steam using $0.5\%$ to $1.5\%$ boiler steam, $8:1$ to $10:1$, standard for Bunker C); **rotary-cup** ($3{,}000$ to $6{,}000\text{ rpm}$; handles dirty oil; cup cleaning is preventive maintenance).

![[ce-burn-02-oil-viscosity-atomization.webp|420]]
*Fuel-oil viscosity versus temperature (15 to 30 cSt band) and three oil atomizer designs.*

- **Gas burners:** **Premix** blends gas and air upstream ($5\%$ to $10\%$ excess air; **flashback** occurs if port velocity drops below flame speed). **Nozzle-mix** mixes at the quarl (no flashback, $\ge 10:1$ turndown, accepts preheated air). **Lift-off/blow-off** occurs when jet velocity exceeds flame speed.
- **Mechanical stokers:** Grate firing for $6$ to $50\text{ mm}$ coal or biomass ($25\%$ to $40\%$ excess air). **Chain/traveling-grate** suits non-caking coal; **spreader** flings coal (fast load response, higher fly ash); **underfeed** pushes coal upward (smokeless for caking coal). **Underfire air** cools bars and burns char; **overfire air** burns volatiles.
- **Pulverized-coal (PC) firing:** Coal ground so **$70\%$ to $80\%$ passes 200-mesh ($75\ \mu\text{m}$)** burns in suspension ($15\%$ to $25\%$ excess air; direct-fired unit system preferred over storage bin). **Primary air** ($20\%$ to $25\%$) dries and conveys coal; **secondary air** ($75\%$ to $80\%$) enters through windbox registers. Mills: low-speed ball, medium-speed bowl/roller (utility standard), high-speed impact (lignite). Lower **HGI** (base $50$) derates mill capacity. Layouts: vertical (anthracite), impact (wet slag), horizontal/wall, and **corner (tangential)** firing (rotating fireball, tilting nozzles).

![[ce-burn-03-stoker-and-pc-firing.webp|420]]
*Mechanical stoker grate, direct-fired pulverized-coal loop, and tangential corner firing.*

- **Cyclone vs. fluidized-bed boilers:** **Cyclone** burns $< 6\text{ mm}$ coal above $1{,}650\ ^\circ\text{C}$ ($70\%$ to $80\%$ liquid slag, high thermal $\text{NO}_x$). **BFB/CFB** burns $< 6$ to $12\text{ mm}$ fuel at **$800$ to $900\ ^\circ\text{C}$** with in-bed limestone ($85\%$ to $95\%$ $\text{SO}_2$ capture as $\text{CaSO}_4$, low thermal $\text{NO}_x$).
- **Combustion control and BMS:** Excess air: gas $5\%$ to $10\%$ ($1\%$ to $2\%$ $\text{O}_2$), oil $10\%$ to $15\%$ ($2\%$ to $3\%$ $\text{O}_2$), PC $15\%$ to $25\%$ ($3\%$ to $4.5\%$ $\text{O}_2$), stoker $25\%$ to $40\%$ ($5\%$ to $7\%$ $\text{O}_2$); board benchmark is $\sim 12\%$ dry $\text{CO}_2$. **Cross-limiting** raises air before fuel on ramp-up and cuts fuel before air on ramp-down. **BMS (NFPA 85)** enforces pre-purge ($\ge 25\%$ airflow, $\ge 4$ volume changes), UV/IR flame proving, $5$ to $10\text{ s}$ ignition trial, and **Master Fuel Trip (MFT)**.
- **$\text{NO}_x$ control:** **Thermal $\text{NO}_x$** surges above **$1{,}500\ ^\circ\text{C}$**; **fuel $\text{NO}_x$** is $50\%$ to $80\%$ of coal $\text{NO}_x$. Primary: LNB/OFA and FGR ($10\%$ to $20\%$). Secondary ($4\text{NO} + 4\text{NH}_3 + \text{O}_2 \to 4\text{N}_2 + 6\text{H}_2\text{O}$): **SCR** ($\text{V}_2\text{O}_5/\text{TiO}_2$ catalyst, **$300$ to $400\ ^\circ\text{C}$**, $80\%$ to $90\%+$) vs. **SNCR** (no catalyst, **$850$ to $1{,}100\ ^\circ\text{C}$**, $30\%$ to $60\%$; cold causes ammonia slip, hot oxidizes $\text{NH}_3$ to $\text{NO}$).

![[ce-burn-05-nox-temperature-windows.webp|420]]
*Thermal NOx rise above 1,500 °C and operating windows for SCR and SNCR.*

- **Particulate and $\text{SO}_x$ control:** Settling chambers ($> 40\ \mu\text{m}$), cyclones ($> 10\ \mu\text{m}$), venturi scrubbers (high $\Delta P$), **ESPs** ($40$ to $80\text{ kV}$ DC, $99\%$ to $99.9\%$, $100$ to $300\text{ Pa}$), and **baghouses** ($99.5\%$ to $99.95\%$, $1.0$ to $1.8\text{ kPa}$, $180$ to $260\ ^\circ\text{C}$ max). **Wet limestone forced-oxidation FGD** ($\text{CaCO}_3 + \text{SO}_2 + \tfrac{1}{2}\text{O}_2 + 2\text{H}_2\text{O} \to \text{CaSO}_4\cdot 2\text{H}_2\text{O} + \text{CO}_2$) removes $90\%$ to $98\%$ $\text{SO}_2$, exits saturated at $\sim 50\ ^\circ\text{C}$, and yields gypsum.
- **Flue-gas train:** Course low-dust layout: Economizer ($\sim 370\ ^\circ\text{C}$) $\to$ ESP $\to$ SCR $\to$ APH ($\sim 135\ ^\circ\text{C}$) $\to$ GGH $\to$ Wet FGD ($\sim 50\ ^\circ\text{C}$) $\to$ GGH reheat ($\sim 85\ ^\circ\text{C}$) $\to$ Stack.

![[ce-burn-07-coal-plant-flue-gas-train.webp|420]]
*Coal-plant flue-gas treatment train in low-dust sequence (ESP before SCR) with GGH reheat.*

| Pollutant (RA 8749 Sec. 19) | Category | Limit ($\text{mg/Ncm}$, dry) |
| :---- | :---- | :---- |
| **Particulates (PM)** | Urban/Industrial / Other | $150$ / $200$ |
| **$\text{SO}_x$ (as $\text{SO}_2$)** | New / Existing | $700$ / $1{,}500$ |
| **$\text{NO}_x$ (as $\text{NO}_2$)** | New Coal / New Oil / Existing | $1{,}000$ / $500$ / $1{,}500$ |
| **Carbon Monoxide (CO)** | Any industrial source | $500$ |

## 2. Formulas

**Burners and oil preheat** ($\dot{Q}$ in $\text{kW}$, $\dot{m}$ in $\text{kg/s}$, $\text{HHV}, h_{fg}$ in $\text{kJ/kg}$, $c_p$ in $\text{kJ/(kg}\cdot\text{K)}$): $$\dot{Q}_{\text{in}}=\dot{m}f\text{HHV}=\frac{\dot{Q}{\text{out}}}{\eta_b},\quad \text{TDR}=\frac{\dot{Q}_{\text{max}}}{\dot{Q}_{\text{min}}},\quad \dot{m}_{\text{steam,pre}}=\frac{\dot{m}_f c_p(T_2-T_1)}{\eta_{\text{pre}}h_{fg}}$$

**Gas orifice and Wobbe Index** ($A_{\text{orif}}$ in $\text{m}^2$, $\rho_{\text{up}}$ in $\text{kg/m}^3$, $\Delta P$ in $\text{Pa}$): $$\dot{m}_g=C_d A_{\text{orif}}\sqrt{2\rho_{\text{up}}\Delta P},\qquad W_I=\frac{\text{HHV}_v}{\sqrt{\text{SG}}}$$

**Stokers and PC mills** ($A_g$ in $\text{m}^2$, $V_f$ in $\text{m}^3$, $a$ = ash fraction, $c_r$ = refuse carbon fraction, $Q_c=32{,}780\text{ kJ/kg}$): $$\text{GHRR}=\frac{\dot{m}_f\text{HHV}}{A_g},\quad \text{FVHRR}=\frac{\dot{m}f\text{HHV}}{V_f},\quad e{\text{grate}}=1-\frac{m_c Q_c}{\text{HHV}}$$ Ash balance: $m_{\text{refuse}}=a/(1-c_r)$, $m_c=c_r m_{\text{refuse}}$. Boiler-furnace efficiency: $e_{bf}=\dot{m}_s(h_s-h_f)/(\dot{m}f\text{HHV}-\dot{m}{\text{ash}}Q_{\text{ash}})$. Running mills: $N_{\text{run}}=\lceil\dot{m}_f/(C_{\text{rated}}F_{\text{HGI}})\rceil$.

**ESP Deutsch-Anderson** ($w$ in $\text{m/s}$, $A$ in $\text{m}^2$, $Q$ = actual flow in $\text{m}^3\text{/s}$): $$\eta=1-\frac{C_{\text{out}}}{C_{\text{in}}}=1-\exp(-w\cdot\text{SCA}),\qquad \text{SCA}=\frac{A}{Q}=-\frac{\ln(1-\eta)}{w}$$

**Wet limestone FGD** ($\text{S}=32$, $\text{SO}_2=64$, $\text{CaCO}3=100$, $\text{CaSO}4\cdot 2\text{H}2\text{O}=172\text{ kg/kmol}$): $$\dot{m}{\text{SO}2,\text{in}}=f{\text{ox}}\dot{m}{\text{S}}\left(\frac{64}{32}\right),\qquad \dot{n}{\text{SO}2,\text{rem}}=\frac{\eta{\text{FGD}}\dot{m}_{\text{SO}_2,\text{in}}}{64}$$ $$\dot{m}_{\text{ls,raw}}=\dot{n}_{\text{SO}2,\text{rem}}\left(\frac{\text{Ca}}{\text{S}}\right)\frac{100}{\text{purity}},\qquad \dot{m}{\text{gypsum}}=172,\dot{n}_{\text{SO}_2,\text{rem}}$$

## 3. Worked answers

**1. Burner rating and oil preheat.** $\dot{m}_s=12{,}000\text{ kg/h}$, $h_g=2{,}784.8$, $h_f=419.04\text{ kJ/kg}$, $\eta_b=84\%$, $\text{HHV}=42{,}500\text{ kJ/kg}$, $c_p=2.05\text{ kJ/(kg}\cdot\text{K)}$, $25\%$ min load, oil $40\to 115\ ^\circ\text{C}$, $h_{fg}=2{,}108.5\text{ kJ/kg}$, $\eta_{\text{pre}}=95\%$. $$\dot{Q}_{\text{out}}=(3.3333\text{ kg/s})(2{,}784.8-419.04\text{ kJ/kg})=7{,}885.87\text{ kW}$$ $$\dot{Q}_{\text{in}}=\frac{7{,}885.87\text{ kW}}{0.84}=\boxed{9.388\text{ MW}},\quad \dot{m}_{f,\text{max}}=\frac{9{,}387.94}{42{,}500}=0.22089\text{ kg/s}=\boxed{795.2\text{ kg/h}}$$ $$\dot{Q}_{\text{min}}=0.25(9.388)=\boxed{2.347\text{ MW}}\ (\boxed{198.8\text{ kg/h}}),\quad \text{TDR}=\frac{1}{0.25}=\boxed{4.0:1}$$ $$\dot{m}_{\text{steam,pre}}=\frac{(0.22089\text{ kg/s})(2.05)(75\text{ K})}{0.95(2{,}108.5\text{ kJ/kg})}=0.01696\text{ kg/s}=\boxed{61.0\text{ kg/h}}$$

**2. Gas orifice and air flow.**[^1] $\text{CH}_4$ ($M=16.04$, $\text{LHV}=50{,}020\text{ kJ/kg}$), $\dot{Q}=2{,}500\text{ kW}$, $25\ ^\circ\text{C}$ ($298.15\text{ K}$), $P_{\text{up}}=116.325\text{ kPa}$, $\Delta P=15{,}000\text{ Pa}$, $C_d=0.78$, $8$ ports, $10\%$ excess air. $$\dot{m}_g=\frac{2{,}500\text{ kW}}{50{,}020\text{ kJ/kg}}=\boxed{0.0500\text{ kg/s}}\ (\boxed{179.9\text{ kg/h}}),\quad \rho_{\text{up}}=\frac{116.325}{(8.3145/16.04)(298.15)}=0.7527\text{ kg/m}^3$$ $$A_{\text{orif}}=\frac{0.04998}{0.78\sqrt{2(0.7527)(15{,}000)}}=\boxed{426.4\text{ mm}^2},\quad d_1=\sqrt{\frac{4(426.42/8)}{\pi}}=\boxed{8.24\text{ mm}}$$ $$(A/F)_t=\frac{2(32+3.76\times 28.013)}{16.04}=17.123,\quad (A/F)a=1.10(17.123)=18.836\text{ kg/kg}$$ $$\dot{m}{\text{air}}=18.836(0.04998)=0.9414\text{ kg/s},\quad \dot{V}_{\text{air}}=\frac{0.9414\text{ kg/s}}{1.1841\text{ kg/m}^3}=\boxed{0.795\text{ m}^3\text{/s}}\ (\boxed{2{,}862\text{ m}^3\text{/h}})$$

**3. Stoker heat release and grate efficiency.** $\dot{m}_f=1{,}800\text{ kg/h}$, $\text{HHV}=27{,}500\text{ kJ/kg}$, $a=0.12$, $A_g=12.0\text{ m}^2$, $V_f=65.0\text{ m}^3$, $c_r=0.18$, $Q_c=32{,}780\text{ kJ/kg}$. $$\dot{Q}_f=(0.500\text{ kg/s})(27{,}500\text{ kJ/kg})=13{,}750\text{ kW}$$ $$\text{GHRR}=\frac{13{,}750}{12.0}=\boxed{1.146\text{ MW/m}^2},\quad \text{FVHRR}=\frac{13{,}750}{65.0}=\boxed{211.5\text{ kW/m}^3}$$ $$m_c=0.18\left(\frac{0.12}{1-0.18}\right)=0.02634\text{ kg C/kg coal},\quad e_{\text{grate}}=1-\frac{0.02634(32{,}780)}{27{,}500}=\boxed{96.86\%}$$

**4. Pulverizer mills and PA/SA split.** $150\text{ MW}$, $\eta_o=36\%$, $\text{HHV}=22{,}000\text{ kJ/kg}$, $(A/F)_a=9.6$, mill $25\text{ t/h}$ ($F_{\text{HGI}}=0.92$), $\text{PA}=22\%$, $1$ standby. $$\dot{m}_f=\frac{150{,}000\text{ kW}}{0.36(22{,}000\text{ kJ/kg})}=\boxed{18.94\text{ kg/s}}=\boxed{68.18\text{ t/h}}$$ $$C_{\text{der}}=25(0.92)=23.00\text{ t/h},\quad N_{\text{run}}=\lceil 68.18/23.00\rceil=\boxed{3\text{ running}}\ (\boxed{4\text{ total}})$$ $$\dot{m}_{\text{air,tot}}=9.6(18.939)=\boxed{181.8\text{ kg/s}},\quad \dot{m}_{\text{PA}}=\boxed{40.0\text{ kg/s}}\ (\boxed{2.11\text{ kg/kg coal}}),\quad \dot{m}_{\text{SA}}=\boxed{141.8\text{ kg/s}}$$

**5. ESP sizing and 1-field trip.** $Q=120\text{ m}^3\text{/s}$ actual ($140\ ^\circ\text{C}$), $C_{\text{in}}=18{,}000\text{ mg/Ncm}$, limit $150\text{ mg/Ncm}$, $w=0.085\text{ m/s}$, $4$ fields. $$\eta_{\text{req}}=1-\frac{150}{18{,}000}=\boxed{99.17\%},\quad \text{SCA}=-\frac{\ln(1-0.99167)}{0.085}=\boxed{56.3\text{ m}^2/(\text{m}^3/\text{s})}$$ $$A=56.32(120\text{ m}^3\text{/s})=\boxed{6{,}759\text{ m}^2}$$ $$\eta'=1-\exp(-0.085\times 0.75\times 56.32)=97.24\%,\quad C_{\text{out}}'=(1-0.97242)(18{,}000)=\boxed{496.5\text{ mg/Ncm}}\ (\text{fails})$$

**6. Wet limestone FGD and RA 8749 check.** $\dot{m}_f=20.0\text{ kg/s}$, $1.8\%\text{ S}$, $f_{\text{ox}}=0.95$, $9.5\text{ Ncm/kg}$, $\eta_{\text{FGD}}=92\%$, $\text{Ca/S}=1.05$, $92\%$ purity. $$\dot{m}_{\text{SO}_2,\text{in}}=0.95(0.018\times 20.0)\left(\frac{64}{32}\right)=0.6840\text{ kg/s},\quad \dot{V}g=20.0(9.5)=190.0\text{ Ncm/s}$$ $$C{\text{SO}2,\text{in}}=\frac{0.6840\times 10^6}{190.0}=\boxed{3{,}600\text{ mg/Ncm}},\quad C{\text{SO}2,\text{out}}=0.08(3{,}600)=\boxed{288\text{ mg/Ncm}}<700\text{ (passes)}$$ $$\dot{n}{\text{SO}2,\text{rem}}=\frac{0.92(0.6840)}{64}=0.0098325\text{ kmol/s}$$ $$\dot{m}{\text{ls,raw}}=\frac{1.05(0.0098325)(100)}{0.92}=1.1222\text{ kg/s}=\boxed{4.04\text{ t/h}},\quad \dot{m}_{\text{gypsum}}=0.0098325(172)=\boxed{6.09\text{ t/h}}$$

## 4. Traps

- **Atomizer on coal burners:** Atomizers belong only to oil burners; coal burners use air registers, a coal-air nozzle, and an ignitor.
- **Rotary-cup maintenance:** Cleaning a rotary cup is **preventive maintenance**.
- **Fuel-oil pollutant and $\text{CO}_2$:** Major oil pollutant is **$\text{SO}_2$**; efficient industrial boilers run near **$12\%$ dry $\text{CO}_2$**.
- **Boiler vs. grate efficiency:** Overall fuel-to-steam transfer is **boiler efficiency**; grate efficiency covers only unburned carbon in ash.
- **Ash-balance slip:** Refuse mass is $a/(1-c_r)$, not $a$; using $c_r a$ underestimates carbon loss.
- **Pulverizer rounding:** Always round **up** for running mills.
- **ESP actual vs. normal flow:** Deutsch-Anderson uses **actual** $Q$ at ESP temperature; RA 8749 uses dry **$\text{Ncm}$** (DENR-EMB $25\ ^\circ\text{C}$, ISO $0\ ^\circ\text{C}$).
- **SCR vs. SNCR swap:** SCR is catalytic ($300$ to $400\ ^\circ\text{C}$, $80\%$ to $90\%+$); SNCR is non-catalytic ($850$ to $1{,}100\ ^\circ\text{C}$, $30\%$ to $60\%$).
- **Gypsum molar mass and $\text{Ca/S}$:** Wet FGD gypsum is dihydrate $\text{CaSO}_4\cdot 2\text{H}_2\text{O}$ ($M=172$), not anhydrous $\text{CaSO}_4$ ($136$). Verify whether $\text{Ca/S}$ is per mole removed or entering.
- **Oil preheat:** Grade 6 needs $100$ to $130\ ^\circ\text{C}$; Grades 1, 2, and 4 need no preheat.
- **RA 8749 new vs. existing:** New $\text{SO}_2$ is $700$ vs. $1{,}500\text{ mg/Ncm}$ existing; new $\text{NO}_x$ splits into $1{,}000$ (coal) and $500\text{ mg/Ncm}$ (oil).
- **Cross-limiting order:** Raise **air before fuel** on ramp-up; cut **fuel before air** on ramp-down.

[^1]: With $M_{\text{N}_2}=28.013\text{ kg/kmol}$, $(A/F)t=17.123$ and $\dot{V}{\text{air}}=2{,}862\text{ m}^3\text{/h}$; rounding $M_{\text{N}_2}$ to $28$ gives $17.117$ and $2{,}861\text{ m}^3\text{/h}$.
