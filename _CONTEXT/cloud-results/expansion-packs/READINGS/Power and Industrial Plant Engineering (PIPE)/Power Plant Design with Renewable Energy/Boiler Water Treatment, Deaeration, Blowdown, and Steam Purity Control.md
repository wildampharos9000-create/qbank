---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Boilers & steam generators"
board-subject: PIPE
status: unread
needs:
  - "[[Water and Environmental Chemistry]]"
  - "[[Steam Generators (Boilers)]]"
tags:
  - reading-pack
  - pipe
  - boilers
  - water-treatment
  - deaeration
  - blowdown
---

# Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control

> [!abstract] Overview
> A modern steam generator evaporates tens to hundreds of tonnes of water every hour while leaving almost every dissolved salt, metal oxide, and silica molecule behind in the drum. This pack follows boiler water from the raw-water intake through external makeup trains, pressurized thermal deaeration, chemical oxygen scavenging, internal drum chemistry, continuous and intermittent blowdown, two-stage blowdown heat recovery, and steam-drum purity control. By the end, you will be able to size external RO and mixed-bed trains, solve steady-flow deaerator mass and energy balances with pump NPSH checks, select the governing blowdown rate under competing TDS, silica, and alkalinity limits, quantify flash-tank and heat-exchanger fuel savings, and evaluate mechanical and vaporous carryover against steam-turbine limits.

**Sources.** Woodruff, Lammers, and Lammers, *Steam Plant Operation* (9e, pp. 425-482); ASME *Consensus on Operating Practices for the Control of Feedwater and Boiler Water Chemistry in Modern Industrial Boilers* (pp. 12-28); EPRI *Cycle Chemistry Guidelines for Fossil Plants* (pp. 3-1 to 4-18); Nag, *Power Plant Engineering* (4e, pp. 318-340); El-Wakil, *Powerplant Technology* (pp. 172-196); Morse, *Power Plant Engineering* (3e, pp. 492-518); PSME *Philippine Mechanical Engineering Code* (Boiler Feedwater Guidelines, pp. 84-88); steam and water properties from IAPWS-IF97 (*Cengel and Boles, Thermodynamics*, 7e, pp. 904-916).

**How to read this pack.** Read Sections 1 through 6 in order, because each stage of the feedwater loop sets the boundary conditions for the next. Work the six numerical examples with a calculator before opening the answer folds; every enthalpy matches standard steam tables. Keep [[Water and Environmental Chemistry]] open if you want a refresher on $\text{CaCO}_3$ equivalent weights or lime-soda stoichiometry, and [[Steam Generators (Boilers)]] for drum-boiler circulation and efficiency definitions.

**Assumed background.** You should already know how to express water hardness and alkalinity as $\text{mg/L}$ $\text{CaCO}_3$, balance basic lime-soda softening and sodium-zeolite regeneration ([[Water and Environmental Chemistry]]), read saturated and superheated steam tables, and write the boiler energy balance $\eta_b = \dot m_s(h_s - h_{fw})/(\dot m_f Q_h)$ ([[Steam Generators (Boilers)]]). For the feedwater pump casing and condenser hotwell layout, see [[Condensers, Cooling Towers and Feedwater Pumps]] and [[Steam Power Plant Layout, Circuits and Components]].

---

## 1. Why boiler water purity scales with pressure, and external makeup trains

Look inside a furnace waterwall tube during full-load operation. Fire-side gas temperatures exceed $1{,}200\ ^\circ\text{C}$, and heat flux across the carbon-steel wall reaches $200$ to $400\text{ kW/m}^2$. The steel survives only because boiling water on the inside surface strips heat away so rapidly that the tube metal stays within $20$ to $40\ ^\circ\text{C}$ of the saturation temperature $T_{\text{sat}}(p)$. Now deposit a $1.5\text{ mm}$ crust of calcium sulfate ($\text{CaSO}_4$) or silica ($\text{SiO}_2$) on that inner wall. Carbon steel has a thermal conductivity near $45\text{ W/(m}\cdot\text{K)}$, whereas hard calcium sulfate scale conducts at roughly $1.5$ to $2.5\text{ W/(m}\cdot\text{K)}$ and porous silica scale drops as low as $0.2$ to $0.6\text{ W/(m}\cdot\text{K)}$ *(Woodruff et al., p. 431)*. That thin insulating layer forces a steep temperature jump across the scale, driving the steel wall above its $450$ to $500\ ^\circ\text{C}$ creep limit until the tube bulges, blisters, and ruptures.

Worse still, the worst scale-forming salts obey **inverse solubility**: as water temperature rises, the solubility of calcium sulfate ($\text{CaSO}_4$), magnesium sulfate ($\text{MgSO}_4$), and calcium carbonate ($\text{CaCO}_3$) *decreases* rather than increases *(Morse, p. 495)*. They precipitate preferentially on the hottest heat-transfer surfaces, right where insulation causes the fastest failure. Bicarbonates such as $\text{Ca(HCO}_3)_2$ and $\text{Mg(HCO}_3)_2$ decompose on heating into soft carbonate sludge and corrosive $\text{CO}_2$ gas, whereas sulfates and silicates bake into dense, glass-hard scale.

As boiler pressure rises, two physical effects tighten water-purity limits by orders of magnitude:
1. Higher pressure means higher $T_{\text{sat}}$ (from $180\ ^\circ\text{C}$ at $1.0\text{ MPa}$ to $352\ ^\circ\text{C}$ at $17.0\text{ MPa}$), leaving a much narrower margin between normal wall temperature and the creep limit of steel.
2. Higher pressure lowers the density ratio $\rho_f/\rho_g$ between water and steam, making mechanical separation harder and driving dissolved silica directly into the vapor phase (Section 6). In a **supercritical once-through boiler** ($p > 22.06\text{ MPa}$), there is no steam drum and no blowdown at all: every microgram of dissolved solid entering the feedwater either deposits inside the furnace tubes or flies straight into the steam turbine.

> [!info] Make-up water and feedwater
> **Boiler feedwater** is the mixture of returned **condensate** from the turbine condenser (or process heat exchangers) and treated **make-up water** added to replace steam and water lost through blowdown, sootblowing, vent steam, and leaks *(Nag, p. 319)*. **External treatment** removes suspended solids, hardness, alkalinity, dissolved solids, and silica *before* make-up water enters the boiler cycle; **internal treatment** conditions the water *inside* the feedline and boiler drum.

### ASME and PSME feedwater and boiler-water quality targets

Table 1 summarizes consensus ASME guidelines alongside Philippine PSME Code baseline limits for industrial boilers. Notice how allowable drum TDS falls by a factor of over 200 between a low-pressure fire-tube boiler and a high-pressure utility drum boiler.

| Drum pressure range | Feedwater hardness ($\text{ppm CaCO}_3$) | Feedwater dissolved $\text{O}_2$ ($\text{ppb}$) | Max drum TDS ($\text{ppm}$) | Max drum total alkalinity ($\text{ppm CaCO}_3$) | Max drum $\text{SiO}_2$ ($\text{ppm}$) | Typical external makeup train |
|---|---|---|---|---|---|---|
| $0$ to $2.0\text{ MPa}$ ($0$ to $300\text{ psig}$) | $\le 0.30$ | $\le 7$ | $3{,}500$ | $700$ | $150$ | Clarifier + Na-zeolite softener (+ dealkalizer) |
| $2.1$ to $4.1\text{ MPa}$ ($301$ to $600\text{ psig}$) | $\le 0.20$ | $\le 7$ | $2{,}500$ to $3{,}000$ | $500$ to $600$ | $40$ to $90$ | Clarifier + RO or 2-bed demineralizer |
| $4.2$ to $6.2\text{ MPa}$ ($601$ to $900\text{ psig}$) | $\le 0.05$ | $\le 7$ | $1{,}000$ to $1{,}500$ | $200$ to $300$ | $10$ to $20$ | UF + RO + 2-bed demineralizer |
| $6.3$ to $10.3\text{ MPa}$ ($901$ to $1{,}500\text{ psig}$) | $\approx 0$ (ND) | $\le 7$ | $100$ to $500$ | $50$ to $150$ | $1$ to $5$ | UF + RO + mixed-bed polisher |
| $> 13.8\text{ MPa}$ ($> 2{,}000\text{ psig}$) / Supercritical | ND | $\le 5$ | $\le 15$ ($< 0.05$ SC) | Zero free caustic | $\le 0.2$ ($\le 0.01$ SC) | Double-pass RO + mixed-bed + full-flow condensate polisher |

*(Adapted from ASME Consensus Guidelines, pp. 14-19; EPRI Cycle Chemistry Guidelines, p. 3-8. ND = not detectable.)*

> [!tip] Quick fact
> Under Philippine PSME Code baseline guidelines for raw ground or surface water supplied to low-pressure industrial boilers, treated feedwater hardness is held to **$0$ to $10\text{ ppm}$** and boiler-water alkalinity is maintained at **$\text{pH } 10$ to $11$** (commonly centered around **$\text{pH } 10.5$** to minimize steel corrosion) *(PSME Code, p. 85)*. Higher-pressure water-tube boilers require much stricter ASME limits from Table 1.

### External makeup water treatment trains

In [[Water and Environmental Chemistry]], you studied the chemistry of **lime-soda softening** (which precipitates $\text{CaCO}_3$ and $\text{Mg(OH)}_2$ using $\text{Ca(OH)}_2$ and $\text{Na}_2\text{CO}_3$) and **sodium-zeolite softening** (which swaps $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ for $\text{Na}^{+}$ without lowering total dissolved solids). In a power plant, those processes are arranged into multi-stage **external treatment trains** matched to drum pressure:

![[bwt-01-external-treatment-trains.webp|480]]
*External boiler makeup treatment trains organized by boiler pressure class, from sodium-zeolite softening for low-pressure package units to double-pass RO, mixed-bed polishing, and full-flow condensate polishing for supercritical steam plants.*

1. **Clarification, coagulation, and filtration.** Removes suspended silt, clay, organics, and turbidity using alum ($\text{Al}_2(\text{SO}_4)_3$) or ferric coagulants, flocculation basins, and multimedia or ultrafiltration (UF) membranes.
2. **Softening (low-pressure boilers).** Sodium-zeolite exchange removes hardness to $< 1\text{ ppm}$, while $\text{Na}^+$ salts remain in solution. Because TDS stays unchanged, blowdown rate remains relatively high.
3. **Reverse Osmosis (RO).** Forces clarified water across semipermeable membranes at $1.0$ to $2.0\text{ MPa}$ (brackish water) to reject $95\%$ to $99\%$ of dissolved ions, organics, and silica. Key mass-balance definitions:
   $$R = \frac{Q_p}{Q_f}, \qquad \text{SR} = 1 - \frac{C_p}{C_f}, \qquad Q_f C_f = Q_p C_p + Q_r C_r$$
   where $R$ is the **recovery fraction** (typically $0.75$ to $0.85$), $\text{SR}$ is the **salt rejection**, and subscripts $f$, $p$, and $r$ denote feed, permeate, and reject (brine).
4. **Ion-exchange demineralization (deionization).** Removes both cations and anions completely. A **strong-acid cation (SAC)** resin in the $\text{H}^+$ form exchanges all metal cations for $\text{H}^+$; a **degasifier (decarbonator)** strips the resulting $\text{CO}_2$; a **strong-base anion (SBA)** resin in the $\text{OH}^-$ form exchanges $\text{Cl}^-$, $\text{SO}_4^{2-}$, and $\text{HSiO}_3^-$ for $\text{OH}^-$, which combines with $\text{H}^+$ to form pure $\text{H}_2\text{O}$. A **mixed-bed polisher** intimately mixes $\text{H}^+$ and $\text{OH}^-$ resins in one vessel to achieve outlet conductivity $< 0.1\ \mu\text{S/cm}$ and $\text{SiO}_2 < 10\text{ ppb}$.
5. **Condensate polishing.** High-pressure drum and once-through units also pass $100\%$ of returned turbine condensate through deep-bed or powdered-resin **condensate polishers** to catch condenser tube leaks (cooling water ingress) and iron/copper corrosion products before they reach the boiler *(El-Wakil, p. 184)*.

> [!example] Worked Example 1: External RO and mixed-bed demineralizer sizing
> A $120\text{ MW}$ utility steam plant requires $Q_p = 18.0\text{ m}^3\text{/h}$ of demineralized make-up water. Clarified raw water carries an ionic load of $C_f = 320\text{ mg/L}$ as $\text{CaCO}_3$. An RO skid upstream of the mixed-bed polisher runs at recovery $R = 80\%$ and salt rejection $\text{SR} = 97.5\%$. The downstream mixed-bed polisher holds $V_{\text{resin}} = 2.0\text{ m}^3$ of resin with an operating capacity of $30.0\text{ kg CaCO}_3\text{/m}^3$.
>
> Determine: (a) the required RO feed flow $Q_f$, reject flow $Q_r$, permeate concentration $C_p$, and reject concentration $C_r$; (b) the mixed-bed run length in hours and days between regenerations; and (c) how much longer the resin lasts compared to feeding raw water straight to the mixed bed without RO.
>
> **Given:** $Q_p = 18.0\text{ m}^3\text{/h}$, $C_f = 320\text{ mg/L}$, $R = 0.80$, $\text{SR} = 0.975$, $V_{\text{resin}} = 2.0\text{ m}^3$, capacity $= 30.0\text{ kg CaCO}_3\text{/m}^3$.
>
> **Solution:**
> 1. **RO flow rates:**
>    $$Q_f = \frac{Q_p}{R} = \frac{18.0}{0.80} = 22.50\text{ m}^3\text{/h}, \qquad Q_r = Q_f - Q_p = 22.50 - 18.0 = 4.50\text{ m}^3\text{/h}$$
> 2. **RO permeate and reject concentrations:**
>    $$C_p = C_f(1 - \text{SR}) = 320(1 - 0.975) = 8.00\text{ mg/L as CaCO}_3$$
>    From the salt mass balance $Q_f C_f = Q_p C_p + Q_r C_r$:
>    $$C_r = \frac{Q_f C_f - Q_p C_p}{Q_r} = \frac{(22.50)(320) - (18.0)(8.00)}{4.50} = \frac{7{,}200 - 144}{4.50} = 1{,}568\text{ mg/L as CaCO}_3$$
> 3. **Mixed-bed capacity and run length:**
>    Note that $1\text{ mg/L} = 1\text{ g/m}^3 = 10^{-3}\text{ kg/m}^3$.
>    $$\text{Total capacity} = V_{\text{resin}} \times 30.0 = 2.0 \times 30.0 = 60.0\text{ kg CaCO}_3$$
>    $$\text{Ionic load after RO} = Q_p C_p \times 10^{-3} = 18.0 \times 8.00 \times 10^{-3} = 0.1440\text{ kg CaCO}_3\text{/h}$$
>    $$t_{\text{run}} = \frac{60.0}{0.1440} = 416.7\text{ h} = 17.36\text{ days}$$
> 4. **Comparison without RO:**
>    Without RO, the ionic load is $18.0 \times 320 \times 10^{-3} = 5.76\text{ kg CaCO}_3\text{/h}$, so the same bed exhausts in $60.0 / 5.76 = 10.42\text{ h}$. Placing RO ahead of the polisher extends resin run length by a factor of $1 / (1 - \text{SR}) = 1 / 0.025 = 40\times$, This cuts acid and caustic regenerant consumption by $97.5\%$.
>
> > [!success] Answer
> > (a) $Q_f = 22.50\text{ m}^3\text{/h}$, $Q_r = 4.50\text{ m}^3\text{/h}$, $C_p = 8.00\text{ mg/L}$, $C_r = 1{,}568\text{ mg/L}$ as $\text{CaCO}_3$; (b) $416.7\text{ h}$ ($17.36\text{ days}$); (c) $40\times$ longer than without RO ($10.42\text{ h}$).

---

## 2. Thermal deaeration and feedwater heating

Demineralizing water strips dissolved salts, yet leaves dissolved atmospheric gases untouched. Cold make-up water at $25\ ^\circ\text{C}$ holds roughly $8.3\text{ mg/L}$ ($8{,}300\text{ ppb}$) of dissolved oxygen ($\text{O}_2$) plus dissolved carbon dioxide ($\text{CO}_2$). Inside a hot economizer or boiler tube, dissolved $\text{O}_2$ drives intense, localized **pitting corrosion** that can perforate a thick steel tube wall in months even when total metal loss is small. Dissolved $\text{CO}_2$ forms carbonic acid ($\text{H}_2\text{CO}_3$), lowering condensate pH and cutting smooth **grooving and thinning** along the bottom of condensate return lines *(Woodruff et al., p. 438)*.

Removing these gases relies on **Henry's law** and the boiling-point behavior of water. At equilibrium, the concentration $C_i$ of a dissolved gas $i$ in liquid water is proportional to its partial pressure $p_i$ in the gas space above the liquid:
$$C_i = k_H(T)\, p_i$$
Heating water reduces the solubility constant $k_H(T)$ sharply, which is why even an unpressurized boiler feed tank is heated to roughly **$85\ ^\circ\text{C}$** to drive off most dissolved gas *(PSME Code, p. 86)*. To strip oxygen down to the ASME target of **$\le 7\text{ ppb}$** ($0.007\text{ mg/L}$), however, you must heat the water all the way to its **saturation temperature** $T_{\text{sat}}(p_{\text{da}})$ inside a **pressurized thermal deaerator**. At saturation, the vapor space is pure steam ($p_{\text{steam}} \approx p_{\text{da}}$), so by Dalton's law the partial pressures of $\text{O}_2$ and $\text{CO}_2$ drop toward zero ($p_{\text{O}_2} \to 0$). Simultaneously, breaking the water into fine droplets or thin sheets speeds mass transfer from the liquid interior to the steam phase, and a continuous purge through the **vent condenser** sweeps released gases out of the shell so they cannot redissolve.

> [!info] Thermal deaerator (deaerating open feedwater heater)
> A **thermal deaerator** is a direct-contact (open) feedwater heater in which turbine extraction steam or auxiliary exhaust steam mixes directly with incoming condensate and make-up water, heating the water to saturation at the shell pressure $p_{\text{da}}$ while stripping dissolved $\text{O}_2$ and $\text{CO}_2$ to the atmosphere through a vent condenser *(Nag, p. 324; [[Steam Power Plant Layout, Circuits and Components]])*.

### Pressurized vs. atmospheric deaerators and internal designs

Why do modern steam plants use a **pressurized deaerator** ($0.15$ to $0.80\text{ MPa abs}$, saturation temperature $111$ to $170\ ^\circ\text{C}$) rather than an atmospheric or vacuum deaerator?
- **Higher oxygen removal:** operating at higher temperature lowers water viscosity and gas solubility, which holds outlet $\text{O}_2$ at or below $7\text{ ppb}$ without vacuum ejectors.
- **No air in-leakage:** because shell pressure stays above atmospheric pressure, any flange or gland leak blows steam *out* rather than sucking air *in*.
- **Steam blanket protection:** a pressurized steam blanket fills the space above the storage-tank water level, keeping $p_{\text{O}_2} \approx 0$ so released oxygen cannot redissolve into the stored feedwater *(Woodruff et al., p. 456)*.

Two internal geometries dominate industrial and utility plants:
- **Spray-tray deaerator:** incoming cold water is sprayed through spring-loaded nozzles into a steam-filled dome (removing $\sim 95\%$ of gases), then cascades down perforated stainless-steel **scrubbing trays** against counterflowing steam (removing the remaining gas to $\le 7\text{ ppb}$) before falling into the horizontal storage tank.
- **Spray-scrubber deaerator:** replaces trays with a steam-atomizing scrubber chamber, giving compact dimensions and stable performance under marine pitching or rapid load swings.

![[bwt-02-deaerator-cutaway-balance.webp|480]]
*Cutaway of a pressurized spray-tray thermal deaerator showing the spray dome, counterflow scrubbing trays, vent condenser, protective steam blanket, steady-flow control-volume balance, and static elevation head $Z_{\text{da}}$ above the boiler feed pump.*

### Steady-flow mass and energy balance

Draw a control volume around the deaerator shell (Figure 2). Incoming streams are combined condensate plus treated make-up ($\dot m_c$, enthalpy $h_c$) and heating steam ($\dot m_s$, enthalpy $h_s$). Outgoing streams are deaerated saturated feedwater leaving the storage tank ($\dot m_{fw}$, enthalpy $h_{f,\text{da}}$ at $p_{\text{da}}$) and vent steam carrying away the non-condensable gases ($\dot m_v$, enthalpy $h_{g,\text{da}}$ at $p_{\text{da}}$, typically $0.1\%$ to $0.5\%$ of $\dot m_{fw}$). Neglecting shell heat loss:
$$\dot m_c + \dot m_s = \dot m_{fw} + \dot m_v$$
$$\dot m_c h_c + \dot m_s h_s = \dot m_{fw} h_{f,\text{da}} + \dot m_v h_{g,\text{da}}$$
Eliminating $\dot m_c = \dot m_{fw} + \dot m_v - \dot m_s$ solves directly for the required heating-steam mass flow rate:
$$\dot m_s = \frac{\dot m_{fw}(h_{f,\text{da}} - h_c) + \dot m_v(h_{g,\text{da}} - h_c)}{h_s - h_c}$$
Notice that when vent steam is neglected ($\dot m_v \approx 0$), this reduces to the standard open feedwater heater energy balance from Rankine cycle analysis.

### Feedwater piping, NPSH elevation, and boiler feedline valves

Because water leaves the deaerator storage tank as a **saturated liquid** ($p_{\text{da}} = p_v(T_{\text{sat}})$), the pressure-margin term $(p_{\text{da}} - p_v)/(\rho g)$ in the pump suction equation is **identically zero**. The boiler feed pump (BFP) gets 100% of its available Net Positive Suction Head ($\text{NPSH}_A$) from the **static elevation height** $Z_{\text{da}}$ of the deaerator water level above the pump centerline, minus suction-line friction and entrance losses $h_{\text{loss}}$:
$$\text{NPSH}_A = Z_{\text{da}} - h_{\text{loss}} \ge \text{NPSH}_R + \Delta Z_{\text{margin}}$$
That is why utility plants mount the deaerator high on the turbine-hall steelwork, **$10$ to $25\text{ m}$** directly above the ground-floor BFP ([[Condensers, Cooling Towers and Feedwater Pumps]]). The extra margin $\Delta Z_{\text{margin}}$ protects the pump against flashing during a sudden turbine trip, when extraction steam shuts off and deaerator shell pressure drops faster than the hot water in the downcomer can cool *(Nag, p. 326)*. Even in small atmospheric hotwell systems pumping hot water ($\sim 85\ ^\circ\text{C}$), the feed pump must sit at least **$1{,}220\text{ mm}$ ($4\text{ ft}$)** below the hotwell water level to prevent vapor locking *(Morse, p. 512)*.

> [!tip] Quick fact
> On the boiler feedwater line entering the drum, the **feed-stop valve** is always installed **closest to the boiler**, and the **feed-check valve** sits just upstream of it (between the pump and the stop valve). That way, the check valve prevents boiler water from backing out into the feedline if the pump trips, while the stop valve lets maintenance crews isolate boiler pressure to repair the check valve while the boiler is hot *(Woodruff et al., p. 168)*.

> [!example] Worked Example 2: Pressurized deaerator balance and BFP elevation
> A pressurized spray-tray deaerator operates at $p_{\text{da}} = 0.40\text{ MPa abs}$ and supplies $\dot m_{fw} = 85.0\text{ kg/s}$ of saturated boiler feedwater. Turbine extraction steam enters at $0.40\text{ MPa}$ and $180\ ^\circ\text{C}$. Combined condensate and treated make-up enters at $65\ ^\circ\text{C}$. Vent steam loss is $0.25\%$ of the feedwater flow. The boiler feed pump requires $\text{NPSH}_R = 7.5\text{ m}$, suction piping losses are $h_{\text{loss}} = 1.8\text{ m}$, and a $2.5\text{ m}$ transient pressure-decay margin is specified.
>
> Find: (a) the required extraction steam flow $\dot m_s$ and incoming condensate flow $\dot m_c$; and (b) the minimum steady-state and design elevations $Z_{\text{da}}$ of the deaerator water level above the BFP centerline.
>
> **Steam properties (IAPWS-IF97):**
> - At $0.40\text{ MPa}$ saturated: $T_{\text{sat}} = 143.61\ ^\circ\text{C}$, $h_{f,\text{da}} = 604.72\text{ kJ/kg}$, $h_{g,\text{da}} = 2{,}738.06\text{ kJ/kg}$.
> - Extraction steam at $0.40\text{ MPa}, 180\ ^\circ\text{C}$: $h_s = 2{,}818.64\text{ kJ/kg}$.
> - Incoming condensate at $65\ ^\circ\text{C}$ ($0.40\text{ MPa}$): $h_c = 272.39\text{ kJ/kg}$.
>
> **Solution:**
> 1. **Vent steam flow:**
>    $$\dot m_v = 0.0025 \times 85.0 = 0.2125\text{ kg/s}\quad (765.0\text{ kg/h})$$
> 2. **Extraction steam and condensate flow:**
>    $$\dot m_s = \frac{85.0(604.72 - 272.39) + 0.2125(2{,}738.06 - 272.39)}{2{,}818.64 - 272.39}$$
>    $$\dot m_s = \frac{28{,}248.1 + 524.0}{2{,}546.25} = 11.30\text{ kg/s}\quad (13.29\%\text{ of feedwater})$$
>    $$\dot m_c = \dot m_{fw} + \dot m_v - \dot m_s = 85.0 + 0.2125 - 11.30 = 73.91\text{ kg/s}$$
> 3. **Deaerator elevation above BFP:**
>    Because the stored water is saturated ($p_{\text{da}} = p_v$), the pressure head term vanishes:
>    $$Z_{\min,\text{steady}} = \text{NPSH}_R + h_{\text{loss}} = 7.5 + 1.8 = 9.3\text{ m}$$
>    $$Z_{\text{design}} = 9.3 + 2.5 = 11.8\text{ m}$$
>
> > [!success] Answer
> > (a) $\dot m_s = 11.30\text{ kg/s}$ ($13.29\%$ of feedwater), $\dot m_c = 73.91\text{ kg/s}$; (b) $Z_{\min,\text{steady}} = 9.3\text{ m}$, $Z_{\text{design}} = 11.8\text{ m}$ above the BFP centerline.

---

## 3. Chemical oxygen scavenging, condensate protection, and internal drum chemistry

Even a well-tuned pressurized deaerator leaves $5$ to $7\text{ ppb}$ of dissolved oxygen in the storage tank, and brief startups or load swings can push oxygen higher. To polish dissolved $\text{O}_2$ to zero and protect the steel inside the feedlines, economizer, drum, and condensate return piping, plant chemists inject three families of internal treatment chemicals.

### Chemical oxygen scavengers

Injected directly into the deaerator storage tank outlet (ahead of the BFP), oxygen scavengers react with residual $\text{O}_2$ before the water hits the hot economizer tubes:

1. **Sodium sulfite ($\text{Na}_2\text{SO}_3$, low- and medium-pressure boilers $\le 6.2\text{ MPa}$):**
   $$2\text{Na}_2\text{SO}_3 + \text{O}_2 \longrightarrow 2\text{Na}_2\text{SO}_4$$
   Stoichiometrically, $2 \times 126.04 = 252.08\text{ g}$ of $\text{Na}_2\text{SO}_3$ consumes $32.00\text{ g}$ of $\text{O}_2$, which equals **$7.88\text{ mg Na}_2\text{SO}_3$ per $\text{mg O}_2$** (plants typically dose $10\%$ to $20\%$ excess and hold $20$ to $40\text{ ppm}$ sulfite residual in the drum). Sulfite is fast, inexpensive, and safe for food-grade steam, **but it has two strict limits**: it adds dissolved solids ($\text{Na}_2\text{SO}_4$) to the boiler water, and above roughly **$6.2\text{ MPa}$ ($900\text{ psig}$, $T_{\text{sat}} \approx 278\ ^\circ\text{C}$)** it thermally decomposes into corrosive $\text{SO}_2$ and $\text{H}_2\text{S}$ gas that attacks the turbine and condensate lines *(ASME Guidelines, p. 22)*.

2. **Hydrazine ($\text{N}_2\text{H}_4$, high-pressure boilers $> 6.2\text{ MPa}$):**
   $$\text{N}_2\text{H}_4 + \text{O}_2 \longrightarrow \text{N}_2\uparrow + 2\text{H}_2\text{O}$$
   Stoichiometrically, $32.05\text{ g}$ of $\text{N}_2\text{H}_4$ consumes $32.00\text{ g}$ of $\text{O}_2$, which equals **$1.00\text{ mg N}_2\text{H}_4$ per $\text{mg O}_2$**. Hydrazine adds **zero dissolved solids** and also passivates rust ($\text{Fe}_2\text{O}_3$) into protective black **magnetite** ($\text{Fe}_3\text{O}_4$):
   $$6\text{Fe}_2\text{O}_3 + \text{N}_2\text{H}_4 \longrightarrow 4\text{Fe}_3\text{O}_4 + \text{N}_2 + 2\text{H}_2\text{O}$$
   Above $270\ ^\circ\text{C}$, excess hydrazine decomposes into ammonia ($\text{NH}_3$), which boosts condensate pH (though high $\text{NH}_3$ with $\text{O}_2$ can corrode copper-alloy condenser tubes). Because liquid hydrazine is toxic and a suspected carcinogen, many modern plants substitute volatile organic scavengers such as **carbohydrazide** or **DEHA** (diethylhydroxylamine), which also add zero solids.

### Condensate return line protection (amines)

To prevent carbonic acid ($\text{H}_2\text{CO}_3$) grooving in steam and condensate piping, plants dose two classes of volatile amines *(Woodruff et al., p. 446)*:
- **Neutralizing amines** (morpholine, cyclohexylamine, ammonia): volatilize with the steam, condense with the water, and neutralize $\text{H}_2\text{CO}_3$ to hold condensate pH at $8.5$ to $9.2$.
- **Filming amines** (octadecylamine): form a thin, water-repellent (hydrophobic) monomolecular barrier on the pipe wall that physically blocks both $\text{O}_2$ and $\text{CO}_2$ from touching the steel.

### Internal drum treatment programs and steel corrosion physics

Carbon steel inside a boiler does not resist water because steel is noble; it survives because hot, mildly alkaline water builds a tight, adherent barrier of **magnetite ($\text{Fe}_3\text{O}_4$)** on the tube wall. Figure 3(a) shows the classic U-shaped steel corrosion curve against boiler-water pH: magnetite is stable and corrosion stays minimal across **$\text{pH } 9.5$ to $11.5$**. Outside that window, magnetite dissolves, exposing bare iron to rapid attack from two opposite sides:
- **Acid attack and hydrogen damage ($\text{pH} < 7$ under porous deposits):** chloride or sulfate condenser leaks concentrate under iron-oxide deposits, and local pH drops below $4$. Acid reacts with steel to release atomic hydrogen ($\text{H}$), which diffuses into the steel grain boundaries and reacts with carbon in pearlite ($\text{Fe}_3\text{C} + 4\text{H} \to 3\text{Fe} + \text{CH}_4$). Trapped methane gas cracks the steel with **zero wall thinning**, and the tube fails by sudden brittle window blowout *(EPRI Guidelines, p. 4-5)*.
- **Caustic gouging and caustic embrittlement ($\text{pH} > 12$, free $\text{NaOH}$):** excess free sodium hydroxide ($\text{NaOH}$) concentrates at crevices, riveted seams, or beneath porous steam-blanketed deposits, and dissolve magnetite into soluble sodium ferrate ($\text{Na}_2\text{FeO}_2$). Under tensile stress at riveted joints or rolled tube ends, concentrated free caustic drives intergranular stress-corrosion cracking known as **caustic embrittlement** *(Nag, p. 331)*.

![[bwt-03-internal-chemistry-corrosion-map.webp|480]]
*(a) Carbon-steel corrosion rate versus boiler-water pH showing the protective magnetite window ($\text{pH } 9.5$ to $11.5$) flanked by acid/hydrogen damage and caustic attack; (b) Coordinated/congruent phosphate-pH control map holding the $\text{Na}:\text{PO}_4$ molar ratio between $2.6$ and $3.0$ to prevent free $\text{NaOH}$.*

Internal boiler-water chemistry programs are chosen by pressure to stay inside the safe magnetite window while preventing residual hardness from baking into scale:

| Internal program | Pressure range | Mechanism | Key control limit |
|---|---|---|---|
| **Conventional phosphate-hydroxide** | $< 6\text{ MPa}$ | Doses $\text{Na}_3\text{PO}_4$ + $\text{NaOH}$ + polymer dispersants; precipitates residual $\text{Ca}^{2+}$ as soft hydroxyapatite $\text{Ca}_{10}(\text{PO}_4)_6(\text{OH})_2$ sludge removed by bottom blowdown | Drum $\text{pH } 10.5$ to $11.5$; $\text{PO}_4^{3-}$ $15$ to $40\text{ ppm}$ |
| **Coordinated / congruent phosphate-pH** | $6$ to $16\text{ MPa}$ | Buffers pH using blends of $\text{Na}_3\text{PO}_4$ and $\text{Na}_2\text{HPO}_4$ so **zero free $\text{NaOH}$** exists (Figure 3b) | Molar ratio $\text{Na}:\text{PO}_4 = 2.6$ to $2.8$; $\text{pH } 9.2$ to $10.2$ |
| **All-Volatile Treatment (AVT)** | $> 14\text{ MPa}$ and supercritical | Uses only volatile $\text{NH}_3$ (or amines) + $\text{N}_2\text{H}_4$; adds **zero dissolved solids**; requires ultra-pure demineralized water + condensate polishing | Feedwater $\text{pH } 9.0$ to $9.6$; cation cond. $\le 0.2\ \mu\text{S/cm}$ |
| **Oxygenated Treatment (OT)** | Supercritical once-through (all-ferrous) | Injects $30$ to $150\text{ ppb O}_2$ into ultra-pure water ($\text{cond} < 0.15\ \mu\text{S/cm}$) to grow a denser hematite ($\text{Fe}_2\text{O}_3$) film over magnetite, which suppresses flow-accelerated corrosion (FAC) | $\text{pH } 8.0$ to $8.5$; strict zero-copper metallurgy |

> [!tip] Quick fact
> When sampling hot boiler water from a **salinometer cock** (sampling valve) for pH or TDS testing, always route the sample through a **cooling coil (sample cooler)** down to $\approx 25\ ^\circ\text{C}$ before opening it to atmosphere. If hot drum water flashes into steam at the sample tap, the remaining liquid artificially concentrates (inflating TDS) and loses volatile gases *(Woodruff et al., p. 462)*.

> [!example] Worked Example 3: Chemical oxygen scavenger comparison ($\text{Na}_2\text{SO}_3$ vs. $\text{N}_2\text{H}_4$)
> A $4.0\text{ MPa}$ industrial boiler operates continuously ($24\text{ h/day}$) at a feedwater flow rate of $\dot m_{fw} = 50{,}000\text{ kg/h}$. Mechanical deaeration lowers dissolved oxygen to $15\text{ ppb}$ ($0.015\text{ mg/kg}$). Compare two scavenging options:
> - **Option A:** Sodium sulfite ($\text{Na}_2\text{SO}_3$, $M = 126.04\text{ g/mol}$) dosed at $15\%$ excess over stoichiometry (product $\text{Na}_2\text{SO}_4$, $M = 142.04\text{ g/mol}$).
> - **Option B:** Hydrazine ($\text{N}_2\text{H}_4$, $M = 32.05\text{ g/mol}$) dosed at $20\%$ excess over stoichiometry.
>
> Compute: (a) the daily $\text{O}_2$ load in $\text{g/day}$; (b) the required feedwater dose (ppm) and daily chemical mass ($\text{kg/day}$) for each option; and (c) the dissolved solids added to the feedwater and to the drum at $\text{COC} = 20$.
>
> **Solution:**
> 1. **Daily dissolved oxygen load:**
>    $$\dot m_{\text{O}_2} = 50{,}000\text{ kg/h} \times 24\text{ h/day} \times 0.015\text{ mg/kg} \times 10^{-3}\text{ g/mg} = 18.00\text{ g/day}$$
> 2. **Stoichiometric mass ratios:**
>    $$r_{\text{sulfite}} = \frac{2 \times 126.04}{32.00} = 7.878\text{ mg Na}_2\text{SO}_3\text{/mg O}_2, \qquad r_{\text{hydrazine}} = \frac{32.05}{32.00} = 1.002\text{ mg N}_2\text{H}_4\text{/mg O}_2$$
> 3. **Doses and daily consumption:**
>    - **Option A ($\text{Na}_2\text{SO}_3$, $15\%$ excess):**
>      $$\text{Dose}_A = 0.015 \times 7.878 \times 1.15 = 0.1359\text{ ppm (mg/kg)}$$
>      $$m_A = 50{,}000 \times 24 \times 0.1359 \times 10^{-6} = 0.163\text{ kg/day}\quad (163.1\text{ g/day})$$
>    - **Option B ($\text{N}_2\text{H}_4$, $20\%$ excess):**
>      $$\text{Dose}_B = 0.015 \times 1.002 \times 1.20 = 0.0180\text{ ppm (mg/kg)}$$
>      $$m_B = 50{,}000 \times 24 \times 0.0180 \times 10^{-6} = 0.0216\text{ kg/day}\quad (21.6\text{ g/day})$$
> 4. **Added dissolved solids (TDS):**
>    - **Option A:** Each $\text{mg/kg}$ of $\text{O}_2$ creates $(2 \times 142.04 / 32.00) = 8.878\text{ mg/kg}$ of $\text{Na}_2\text{SO}_4$, plus the $15\%$ unreacted $\text{Na}_2\text{SO}_3$:
>      $$\Delta\text{TDS}_{fw} = 0.015(8.878) + 0.015(7.878)(0.15) = 0.1332 + 0.0177 = 0.1509\text{ ppm}$$
>      At $\text{COC} = 20$, this adds $20 \times 0.1509 = 3.02\text{ ppm}$ to drum TDS (manageable at $4.0\text{ MPa}$, where drum TDS limit is $\sim 2{,}000\text{ ppm}$, which is why sulfite is standard at $4.0\text{ MPa}$).
>    - **Option B:** Reaction products are $\text{N}_2$ gas and $\text{H}_2\text{O}$, so **$\Delta\text{TDS}_{fw} = 0\text{ ppm}$** (mandatory above $6.2\text{ MPa}$).
>
> > [!success] Answer
> > (a) $18.00\text{ g O}_2\text{/day}$; (b) $\text{Na}_2\text{SO}_3$: $0.136\text{ ppm}$ ($0.163\text{ kg/day}$), $\text{N}_2\text{H}_4$: $0.0180\text{ ppm}$ ($0.0216\text{ kg/day}$); (c) Sulfite adds $0.151\text{ ppm}$ feedwater TDS ($3.02\text{ ppm}$ drum TDS at $\text{COC} = 20$); hydrazine adds $0\text{ ppm}$.

---

## 4. Boiler blowdown mass balance, methods, and efficiency penalty

Every kilogram of dry steam that leaves the drum carries away pure $\text{H}_2\text{O}$ vapor and leaves its dissolved solids behind. If a boiler evaporates $25{,}000\text{ kg/h}$ of feedwater containing $120\text{ ppm}$ TDS with no water drained out, the drum accumulates $3.0\text{ kg}$ of dissolved salts every single hour. Within a shift, drum TDS crosses the foaming threshold, water slugs surge into the superheater, and scale bakes onto the risers. **Blowdown** is the controlled draining of concentrated boiler water to hold dissolved and suspended solids below the drum limits of Table 1.

### Continuous surface blowdown vs. intermittent bottom blowdown

Power boilers use two distinct blowdown systems serving different physical jobs *(Woodruff et al., p. 176)*:
1. **Continuous surface blowdown (CBD):** a small perforated skimmer pipe positioned $50$ to $100\text{ mm}$ below the drum normal water level, where boiling concentrates dissolved solids and floating impurities to their highest value. Controlled by a calibrated metering valve (often automated via a conductivity sensor), CBD maintains steady-state TDS, silica, and alkalinity and routes hot liquid to a **blowdown heat recovery system** (Section 5).
2. **Intermittent bottom blowdown (mud-drum blowdown):** a large-bore line at the lowest point of the mud drum or waterwall lower header fitted with two valves in series (a slow-opening valve and a quick-opening valve). Opened briefly for a few seconds at a time, its job is to flush out heavy precipitated **sludge and sediment** (or to drain the boiler for inspection/repair).

> [!tip] Quick fact
> Always perform **intermittent bottom blowdown at the boiler's lightest steaming load** (never at peak load), when sluggish circulation lets sludge settle to the mud drum and brief draining will not starve heated waterwall risers. Bottom blowdown must always discharge into a **vented blowdown tank (separator)** to flash and cool the water before it enters a sewer *(PSME Code, p. 87; Woodruff et al., p. 178)*.

### Steady-state blowdown mass balance and the governing impurity rule

Using the notation of [[Steam Generators (Boilers)]] and [[Water and Environmental Chemistry]], let $\dot m_{fw}$ be the feedwater flow rate, $\dot m_s$ the steam output, and $\dot m_{bo}$ the continuous blowdown flow rate, with impurity concentrations $C_F$ (feedwater) and $C_B$ (drum boiler water) and negligible solids in dry steam ($C_s \approx 0$):
$$\dot m_{fw} = \dot m_s + \dot m_{bo}, \qquad \dot m_{fw} C_F = \dot m_{bo} C_B$$
Defining the **Cycles of Concentration (COC)** and the **blowdown fraction of feedwater** $b$:
$$\text{COC} = \frac{C_B}{C_F} = \frac{\dot m_{fw}}{\dot m_{bo}}, \qquad b = \frac{\dot m_{bo}}{\dot m_{fw}} = \frac{C_F}{C_B} = \frac{1}{\text{COC}}$$
When the problem gives the **steam generation rate** $\dot m_s$ (which is standard on ME board exams), substitute $\dot m_{fw} = \dot m_s + \dot m_{bo}$ to avoid the classic denominator error:
$$\dot m_{bo} = \dot m_s \frac{b}{1 - b} = \dot m_s \frac{C_F}{C_B - C_F} = \frac{\dot m_s}{\text{COC} - 1}$$

**Governing impurity rule.** Real feedwater has simultaneous ASME limits on **TDS**, **silica ($\text{SiO}_2$)**, and **total alkalinity**. You must compute the maximum allowable COC for each impurity separately:
$$\text{COC}_{\text{gov}} = \min\left(\frac{C_{B,\text{TDS}}}{C_{F,\text{TDS}}},\; \frac{C_{B,\text{SiO}_2}}{C_{F,\text{SiO}_2}},\; \frac{C_{B,\text{Alk}}}{C_{F,\text{Alk}}}\right), \qquad b_{\text{gov}} = \frac{1}{\text{COC}_{\text{gov}}}$$
The impurity with the **smallest COC** (and therefore the **largest required blowdown fraction $b$**) governs the plant.

### Boiler efficiency and fuel penalty of blowdown

Every kilogram of blowdown enters the boiler at feedwater enthalpy $h_{fw}$ and is heated by fuel up to saturated liquid enthalpy $h_{bo} = h_f(p_{\text{drum}})$ before being thrown away. Connecting directly to the boiler energy balance in [[Steam Generators (Boilers)]]:
$$\dot Q_{\text{steam}} = \dot m_s(h_s - h_{fw}), \qquad \dot Q_{bo} = \dot m_{bo}(h_{bo} - h_{fw})$$
If combustion and flue-gas losses leave a gross heat-absorption efficiency $\eta_{\text{abs}} = (\dot Q_{\text{steam}} + \dot Q_{bo})/(\dot m_f Q_h)$, then the **useful steam boiler efficiency** drops to:
$$\eta_{b,\text{useful}} = \frac{\dot m_s(h_s - h_{fw})}{\dot m_f Q_h} = \eta_{\text{abs}} \frac{\dot Q_{\text{steam}}}{\dot Q_{\text{steam}} + \dot Q_{bo}}$$
Figure 4 plots blowdown rate and unrecovered thermal loss against COC. Below $\text{COC} = 5$, fuel waste climbs steeply; above $\text{COC} = 15$, pushing cycles higher saves very little extra fuel while sharply increasing foaming and deposit risk.

![[bwt-04-blowdown-rate-and-fuel-loss.webp|480]]
*(a) Continuous blowdown as a percentage of feedwater ($100/\text{COC}$) and of steam output ($100/(\text{COC}-1)$); (b) Unrecovered blowdown heat loss as a percentage of useful steam heat across three drum pressures, showing the WE4 operating point.*

> [!example] Worked Example 4: Multi-constraint blowdown and boiler efficiency penalty
> A $4.0\text{ MPa}$ water-tube boiler generates $\dot m_s = 25{,}000\text{ kg/h}$ of superheated steam at $420\ ^\circ\text{C}$ from feedwater at $130\ ^\circ\text{C}$. Fuel oil has higher heating value $Q_h = 42{,}500\text{ kJ/kg}$, and $86.0\%$ of fuel energy is absorbed into the water and steam ($\eta_{\text{abs}} = 0.86$).
>
> Feedwater analysis and drum limits are:
> - TDS: $C_F = 120\text{ ppm}$, limit $C_B = 2{,}000\text{ ppm}$
> - Silica ($\text{SiO}_2$): $C_F = 2.5\text{ ppm}$, limit $C_B = 30\text{ ppm}$
> - Total alkalinity: $C_F = 35\text{ ppm}$, limit $C_B = 400\text{ ppm}$ as $\text{CaCO}_3$
>
> Determine: (a) the governing impurity, minimum continuous blowdown rate $\dot m_{bo}$, and required feedwater flow $\dot m_{fw}$; and (b) the blowdown heat loss ($\text{kW}$), extra fuel burned for blowdown ($\text{kg/h}$), and useful boiler efficiency $\eta_{b,\text{useful}}$.
>
> **Steam properties (IAPWS-IF97):**
> - Superheated steam at $4.0\text{ MPa}, 420\ ^\circ\text{C}$: $h_s = 3{,}261.36\text{ kJ/kg}$.
> - Saturated drum liquid at $4.0\text{ MPa}$: $h_{bo} = h_f = 1{,}087.43\text{ kJ/kg}$.
> - Feedwater at $130\ ^\circ\text{C}$ ($4.0\text{ MPa}$): $h_{fw} = 548.92\text{ kJ/kg}$.
>
> **Solution:**
> 1. **Check all three impurity limits:**
>    $$\text{COC}_{\text{TDS}} = \frac{2{,}000}{120} = 16.67\;(b = 6.00\%), \qquad \text{COC}_{\text{SiO}_2} = \frac{30}{2.5} = 12.00\;(b = 8.33\%)$$
>    $$\text{COC}_{\text{Alk}} = \frac{400}{35} = 11.43\;(b = 8.75\%)$$
>    **Total alkalinity** has the smallest COC ($11.43$) and largest blowdown fraction ($b_{\text{gov}} = 0.0875$), so alkalinity governs.
> 2. **Blowdown and feedwater mass flow rates:**
>    $$\dot m_{bo} = \dot m_s \frac{b_{\text{gov}}}{1 - b_{\text{gov}}} = 25{,}000 \times \frac{0.0875}{1 - 0.0875} = 2{,}397.3\text{ kg/h}$$
>    $$\dot m_{fw} = \dot m_s + \dot m_{bo} = 25{,}000 + 2{,}397.3 = 27{,}397.3\text{ kg/h}$$
> 3. **Heat loads, fuel rate, and useful boiler efficiency:**
>    $$\dot Q_{\text{steam}} = \frac{25{,}000(3{,}261.36 - 548.92)}{3{,}600} = 18{,}836.4\text{ kW}$$
>    $$\dot Q_{bo} = \frac{2{,}397.3(1{,}087.43 - 548.92)}{3{,}600} = 358.6\text{ kW}\quad (1.87\%\text{ of total absorbed heat})$$
>    $$\dot m_f = \frac{(18{,}836.4 + 358.6)\times 3{,}600}{0.86 \times 42{,}500} = 1{,}890.6\text{ kg/h}$$
>    $$\dot m_{f,bo} = \frac{358.6 \times 3{,}600}{0.86 \times 42{,}500} = 35.32\text{ kg/h}\text{ burned solely to heat blowdown}$$
>    $$\eta_{b,\text{useful}} = \frac{18{,}836.4 \times 3{,}600}{1{,}890.6 \times 42{,}500} = 0.8439 = 84.39\%$$
>    Blowdown cuts useful boiler efficiency by $1.61$ percentage points (from $86.00\%$ to $84.39\%$).
>
> > [!success] Answer
> > (a) Alkalinity governs ($\text{COC} = 11.43$, $b = 8.75\%$); $\dot m_{bo} = 2{,}397\text{ kg/h}$, $\dot m_{fw} = 27{,}397\text{ kg/h}$; (b) $\dot Q_{bo} = 358.6\text{ kW}$, extra fuel $= 35.3\text{ kg/h}$, $\eta_{b,\text{useful}} = 84.39\%$.

---

## 5. Blowdown heat recovery (flash tank and blowdown heat exchanger)

In Worked Example 4, continuous blowdown threw away $358.6\text{ kW}$ of thermal energy above feedwater enthalpy, and even more relative to cold ambient make-up water at $25\ ^\circ\text{C}$. Yet that blowdown leaves the drum as clean, pressurized saturated liquid at $250\ ^\circ\text{C}$ ($h_f = 1{,}087\text{ kJ/kg}$). Industrial and utility plants routinely recover **$80\%$ to $94\%$** of that energy using a simple **two-stage recovery loop** (Figure 5).

![[bwt-05-blowdown-heat-recovery-loop.webp|480]]
*Two-stage continuous blowdown heat recovery: Stage 1 flashes high-pressure blowdown at constant enthalpy to generate clean low-pressure steam for the deaerator; Stage 2 cools the remaining flash drain against cold make-up water in a counterflow heat exchanger.*

### Stage 1: Flash tank (isenthalpic throttling)

Continuous blowdown passes through a flow-control valve into a **flash tank** held at the deaerator operating pressure $p_{\text{fl}} = p_{\text{da}}$. Because throttling across a valve is **isenthalpic** ($h_{\text{in}} = h_{\text{out}} = h_{f,\text{drum}}$) and $h_{f,\text{drum}} > h_{f,\text{fl}}$, part of the liquid spontaneously boils into **pure, salt-free flash steam**! Solving the flash-tank energy balance $h_{f,\text{drum}} = h_{f,\text{fl}} + x_f h_{fg,\text{fl}}$ gives the **flash fraction** $x_f$:
$$x_f = \frac{h_{f,\text{drum}} - h_{f,\text{fl}}}{h_{fg,\text{fl}}}, \qquad \dot m_{\text{flash}} = x_f \dot m_{bo}, \qquad \dot m_{\text{drain}} = (1 - x_f)\dot m_{bo}$$
The clean flash steam flows straight into the deaerator steam header, where it displaces an equal mass of turbine extraction steam or live boiler steam. Because dissolved salts stay in the liquid drain, flash steam also recovers pure condensate back into the cycle.

### Stage 2: Blowdown heat exchanger (liquid-to-liquid preheating)

The remaining liquid leaving the bottom of the flash tank ($\dot m_{\text{drain}}$ at $T_{\text{sat}}(p_{\text{fl}})$ and enthalpy $h_{f,\text{fl}}$) still carries substantial sensible heat. Routing it through a **counterflow shell-and-tube blowdown heat exchanger** transfers heat to the cold treated make-up water ($\dot m_{mu}$) heading toward the deaerator, while simultaneously cooling the drain down to $\le 45$ to $60\ ^\circ\text{C}$ so it meets municipal sewer temperature limits:
$$\dot Q_{\text{hx}} = \dot m_{\text{drain}}(h_{f,\text{fl}} - h_{\text{drain,out}}) = \dot m_{mu} c_p (T_{mu,\text{out}} - T_{mu,\text{in}})$$

Combining both stages relative to the cold make-up enthalpy $h_{mu,\text{in}}$, the total recovered heat rate and recovery efficiency are:
$$\dot Q_{\text{rec}} = \underbrace{\dot m_{\text{flash}}(h_{g,\text{fl}} - h_{mu,\text{in}})}_{\text{Stage 1: flash steam}} + \underbrace{\dot m_{\text{drain}}(h_{f,\text{fl}} - h_{\text{drain,out}})}_{\text{Stage 2: blowdown HX}}, \qquad \eta_{\text{rec}} = \frac{\dot Q_{\text{rec}}}{\dot m_{bo}(h_{f,\text{drum}} - h_{mu,\text{in}})}$$
The annual fuel mass saved over $N_{\text{hr}}$ operating hours per year is:
$$\Delta m_{f,\text{yr}} = \frac{\dot Q_{\text{rec}} \times 3{,}600 \times N_{\text{hr}}}{\eta_b Q_h}$$

> [!tip] Quick fact
> Never tie **intermittent bottom blowdown** into a continuous blowdown heat exchanger. Bottom blowdown carries heavy mud-drum sludge and scale flakes that rapidly plug small heat-exchanger tubes; route only **continuous surface blowdown** through the flash tank and heat exchanger *(Woodruff et al., p. 180)*.

> [!example] Worked Example 5: Two-stage blowdown heat recovery and annual fuel savings
> A $4.0\text{ MPa}$ boiler has a continuous surface blowdown rate of $\dot m_{bo} = 2{,}400\text{ kg/h}$ (saturated liquid). It enters a two-stage recovery system:
> - **Stage 1:** Flash tank operating at deaerator pressure $p_{\text{fl}} = 0.25\text{ MPa abs}$.
> - **Stage 2:** Counterflow blowdown heat exchanger cooling the flash-tank drain down to $45\ ^\circ\text{C}$ against cold treated make-up water flowing at $\dot m_{mu} = 4{,}800\text{ kg/h}$, entering at $25\ ^\circ\text{C}$ ($c_p = 4.184\text{ kJ/(kg}\cdot\text{K)}$).
>
> The plant runs $8{,}000\text{ h/yr}$ on fuel oil with $Q_h = 42{,}500\text{ kJ/kg}$ at $\eta_b = 85.0\%$. Find: (a) the flash steam fraction $x_f$, flash steam flow $\dot m_{\text{flash}}$, and flash drain flow $\dot m_{\text{drain}}$; (b) the heat recovered in each stage ($\text{kW}$), overall recovery efficiency, and preheated make-up exit temperature $T_{mu,\text{out}}$; and (c) the annual fuel oil saved ($\text{tonnes/yr}$).
>
> **Steam properties (IAPWS-IF97):**
> - Drum saturated liquid at $4.0\text{ MPa}$: $h_{f,\text{drum}} = 1{,}087.43\text{ kJ/kg}$.
> - Flash tank at $0.25\text{ MPa}$: $T_{\text{sat}} = 127.41\ ^\circ\text{C}$, $h_{f,\text{fl}} = 535.35\text{ kJ/kg}$, $h_{g,\text{fl}} = 2{,}716.50\text{ kJ/kg}$, $h_{fg,\text{fl}} = 2{,}181.15\text{ kJ/kg}$.
> - Cold make-up at $25\ ^\circ\text{C}$: $h_{mu,\text{in}} = 105.07\text{ kJ/kg}$; cooled drain at $45\ ^\circ\text{C}$: $h_{\text{drain,out}} = 188.65\text{ kJ/kg}$.
>
> **Solution:**
> 1. **Stage 1 (Flash tank):**
>    $$x_f = \frac{1{,}087.43 - 535.35}{2{,}181.15} = 0.2531 = 25.31\%$$
>    $$\dot m_{\text{flash}} = 0.2531 \times 2{,}400 = 607.5\text{ kg/h}, \qquad \dot m_{\text{drain}} = 2{,}400 - 607.5 = 1{,}792.5\text{ kg/h}$$
>    $$\dot Q_{\text{flash}} = \frac{607.5(2{,}716.50 - 105.07)}{3{,}600} = 440.7\text{ kW}$$
> 2. **Stage 2 (Blowdown heat exchanger):**
>    $$\dot Q_{\text{hx}} = \frac{1{,}792.5(535.35 - 188.65)}{3{,}600} = 172.6\text{ kW}$$
>    $$T_{mu,\text{out}} = 25.0 + \frac{172.6 \times 3{,}600}{4{,}800 \times 4.184} = 25.0 + 30.95 = 55.95\ ^\circ\text{C}$$
> 3. **Total recovery and annual fuel savings:**
>    $$\dot Q_{\text{rec}} = 440.7 + 172.6 = 613.3\text{ kW}, \qquad \dot Q_{\text{avail}} = \frac{2{,}400(1{,}087.43 - 105.07)}{3{,}600} = 654.9\text{ kW}$$
>    $$\eta_{\text{rec}} = \frac{613.3}{654.9} \times 100\% = 93.6\%$$
>    $$\Delta m_{f,\text{yr}} = \frac{613.3 \times 3{,}600 \times 8{,}000}{0.85 \times 42{,}500} = 488{,}934\text{ kg/yr} = 488.9\text{ tonnes/yr}$$
>
> > [!success] Answer
> > (a) $x_f = 25.31\%$, $\dot m_{\text{flash}} = 607.5\text{ kg/h}$, $\dot m_{\text{drain}} = 1{,}792.5\text{ kg/h}$; (b) $\dot Q_{\text{flash}} = 440.7\text{ kW}$, $\dot Q_{\text{hx}} = 172.6\text{ kW}$, $\dot Q_{\text{rec}} = 613.3\text{ kW}$ ($\eta_{\text{rec}} = 93.6\%$), $T_{mu,\text{out}} = 55.95\ ^\circ\text{C}$; (c) $488.9\text{ tonnes/yr}$ of fuel oil saved.

---

## 6. Steam purity, carryover mechanisms, drum internals, and turbine protection

Suppose a $180\text{ t/h}$ utility boiler delivers steam carrying just **$1.0\text{ ppm}$** of dissolved solids. Over an $8{,}000\text{-hour}$ operating year, that "clean" steam carries **$1{,}440\text{ kg}$** of solid salt and silica into the superheater and steam turbine. Soluble salts ($\text{NaCl}$, $\text{NaOH}$, $\text{Na}_2\text{SO}_4$) bake inside superheater tubes (causing tube overheating) and precipitate on high-pressure turbine blades (driving stress-corrosion cracking and rotor unbalance). Insoluble **silica ($\text{SiO}_2$)** rides all the way through the superheater as vapor and condenses into a rock-hard, glassy deposit on the intermediate- and low-pressure turbine blades, shrinking nozzle flow area, cutting stage efficiency, and overloading the axial thrust bearing *(El-Wakil, p. 191; EPRI Guidelines, p. 3-14)*.

### Mechanical carryover vs. vaporous carryover

Impurities escape the steam drum into the steam header through **two distinct physical mechanisms**, and solving only one leaves the turbine exposed:

1. **Mechanical carryover (moisture entrainment):** tiny liquid droplets of boiler water are physically lifted out of the drum by rising steam. Every droplet carries dissolved solids in the **exact concentration of the drum water** $C_B$. If the steam leaves the drum with a mechanical moisture carryover fraction $m_c$ (typically $0.05\%$ to $0.2\%$ in modern drums, i.e., steam dryness $x = 1 - m_c = 99.8\%$ to $99.95\%$):
   $$C_{s,\text{mech}} = m_c \, C_B$$
   Two classic operational upsets cause mechanical carryover to spike:
   - **Foaming:** the formation of persistent bubbles and froth on the drum water surface caused by **chemical factors** (excessive TDS, high alkalinity, suspended solids, organic matter, or oil/soap contamination). Foam fills the steam space and gets swept directly into the steam outlet.
   - **Priming:** violent surging, bumping, and lifting of liquid water slugs into the steam header caused by **mechanical/operational factors** (sudden load swings that drop drum pressure and flash water violently, excessive drum water level, or uneven firing) *(Woodruff et al., p. 436)*.

2. **Vaporous (volatile) carryover:** above roughly **$4.0\text{ MPa}$ ($600\text{ psig}$)**, certain compounds, above all **silica ($\text{SiO}_2$)**, dissolve directly into dense high-pressure steam vapor even when mechanical moisture is **zero** ($m_c = 0$, $100\%$ dry steam). Vaporous silica carryover is governed by the **silica distribution ratio** $K_{\text{SiO}_2}(p, \text{pH})$:
   $$K_{\text{SiO}_2} = \frac{C_{s,\text{vap}}}{C_{B,\text{SiO}_2}}, \qquad C_{s,\text{total}} = C_{s,\text{mech}} + C_{s,\text{vap}} = (m_c + K_{\text{SiO}_2}) C_{B,\text{SiO}_2}$$
   As Figure 6(b) shows, $K_{\text{SiO}_2}$ climbs exponentially with pressure, from $\approx 0.12\%$ at $4.0\text{ MPa}$ to $1.0\%$ at $10.0\text{ MPa}$ and $> 10\%$ at $18.0\text{ MPa}$. To keep steam silica at or below the universal steam-turbine limit of **$20\text{ ppb}$ ($0.020\text{ ppm}$)**, drum water silica must be forced down from $\sim 15\text{ ppm}$ at $4\text{ MPa}$ to $< 2.0\text{ ppm}$ at $10\text{ MPa}$ and $< 0.2\text{ ppm}$ at $18\text{ MPa}$.

### Steam drum internals and the attemperator spray-water trap

Because mechanical carryover depends on droplet entrainment, utility steam drums pack multi-stage separation hardware inside the shell (Figure 6a):
- **Primary centrifugal (cyclone) separators:** force the wet steam-water mixture from the risers into a high-speed vortex; centrifugal force slings dense water droplets outward to the wall and back down into the drum water space.
- **Secondary corrugated chevron (scrubber) dryers:** force the exiting steam through tight zig-zag stainless-steel passages where fine mist coalesces onto the plates and drains away.
- **Submerged feedwater distribution pipe and continuous blowdown skimmer:** distribute cooler incoming feedwater evenly along the drum length without chilling the shell wall, while skimming concentrated water just below normal water level.
- **Steam washing (high-pressure drums):** bubbles saturated steam through a shallow tray of ultra-pure incoming feedwater to scrub both mechanical droplets and volatile silica.

![[bwt-06-drum-internals-and-silica-volatility.webp|480]]
*(a) Cross-section of a high-pressure steam drum showing primary cyclone separators, secondary chevron dryers, submerged feedwater pipe, and continuous blowdown skimmer; (b) Silica vaporous distribution ratio $K_{\text{SiO}_2}$ and the resulting maximum allowable drum silica to hold steam $\text{SiO}_2 \le 20\text{ ppb}$.*

> [!tip] Quick fact
> **The attemperator (desuperheater) spray-water trap:** Spray water injected between superheater stages to regulate final steam temperature **completely bypasses the steam drum**. $100\%$ of the dissolved solids in that spray water evaporate directly into the main steam and fly straight into the turbine. Attemperator spray must therefore be taken from **pure demineralized feedwater or condensate** (ahead of any solid chemical dosing), never from raw, softened, or phosphate-treated drum water *(EPRI Guidelines, p. 3-16)*.

For a spray attemperator injecting mass fraction $f_{\text{spray}} = \dot m_{\text{spray}}/\dot m_{\text{total}}$ of spray water at concentration $C_{\text{spray}}$ into drum steam at concentration $C_{s,\text{drum}}$, the final superheated steam impurity concentration is:
$$C_{s,\text{final}} = (1 - f_{\text{spray}}) C_{s,\text{drum}} + f_{\text{spray}} C_{\text{spray}}$$

Steam purity in operating plants is monitored continuously using an **isokinetic steam sampling nozzle** (ASTM D1066) feeding online **cation conductivity** analyzers (turbine limit typically $\le 0.2\ \mu\text{S/cm}$), **sodium analyzers** ($\le 5$ to $10\text{ ppb}$), and **silica analyzers** ($\le 20\text{ ppb}$).

> [!example] Worked Example 6: Steam silica volatility and attemperator spray contamination
> A $10.0\text{ MPa}$ utility drum boiler delivers $180\text{ t/h}$ ($180{,}000\text{ kg/h}$) of main steam for $8{,}000\text{ h/yr}$. Drum water holds $\text{TDS} = 60\text{ ppm}$ and $\text{SiO}_2 = 1.8\text{ ppm}$ at $\text{pH } 10.0$. Primary cyclones and chevron dryers hold mechanical moisture carryover to $m_c = 0.05\%$ ($0.0005$). At $10.0\text{ MPa}$ and $\text{pH } 10.0$, the silica vaporous distribution ratio is $K_{\text{SiO}_2} = 1.0\%$ ($0.010$).
>
> (a) Calculate the mechanical TDS carryover, mechanical $\text{SiO}_2$ carryover, vaporous $\text{SiO}_2$ carryover, and total steam $\text{SiO}_2$ leaving the drum. Does it meet the $20\text{ ppb}$ turbine limit?
> (b) An interstage spray attemperator injects $f_{\text{spray}} = 4.0\%$ of total main steam flow. Compare the final steam TDS and annual solids entering the turbine if the spray water is (i) pure demineralized feedwater ($0.05\text{ ppm}$ TDS) versus (ii) accidentally contaminated water ($15.0\text{ ppm}$ TDS).
>
> **Solution:**
> 1. **Drum steam carryover (Part a):**
>    $$C_{s,\text{TDS,mech}} = m_c C_{B,\text{TDS}} = 0.0005 \times 60 = 0.0300\text{ ppm} = 30.0\text{ ppb}$$
>    $$C_{s,\text{SiO}_2,\text{mech}} = 0.0005 \times 1.8 = 0.00090\text{ ppm} = 0.90\text{ ppb}$$
>    $$C_{s,\text{SiO}_2,\text{vap}} = K_{\text{SiO}_2} C_{B,\text{SiO}_2} = 0.010 \times 1.8 = 0.0180\text{ ppm} = 18.0\text{ ppb}$$
>    $$C_{s,\text{SiO}_2,\text{tot}} = 0.90 + 18.0 = 18.90\text{ ppb} \le 20\text{ ppb}\quad (\text{PASS})$$
>    Notice that at $10.0\text{ MPa}$, vaporous silica carryover ($18.0\text{ ppb}$) is **$20\times$ larger** than mechanical silica carryover ($0.90\text{ ppb}$); upgrading drum dryers alone cannot fix high silica.
> 2. **Attemperator spray contamination check (Part b):**
>    - **Pure feedwater spray ($0.05\text{ ppm}$):**
>      $$C_{s,\text{final,pure}} = 0.96(0.0300) + 0.04(0.0500) = 0.0288 + 0.0020 = 0.0308\text{ ppm}\;(30.8\text{ ppb})$$
>      $$\text{Annual solids} = 180{,}000 \times 8{,}000 \times 0.0308 \times 10^{-6} = 44.4\text{ kg/yr}$$
>    - **Contaminated spray ($15.0\text{ ppm}$):**
>      $$C_{s,\text{final,bad}} = 0.96(0.0300) + 0.04(15.0) = 0.0288 + 0.6000 = 0.6288\text{ ppm}\;(629\text{ ppb})$$
>      $$\text{Annual solids} = 180{,}000 \times 8{,}000 \times 0.6288 \times 10^{-6} = 905.5\text{ kg/yr}$$
>    Even a $4\%$ spray of $15\text{ ppm}$ water multiplies turbine solids deposition by more than **$20\times$** (to nearly a tonne per year), completely defeating the drum separators.
>
> > [!success] Answer
> > (a) Mechanical TDS $= 30.0\text{ ppb}$, mechanical $\text{SiO}_2 = 0.90\text{ ppb}$, vaporous $\text{SiO}_2 = 18.0\text{ ppb}$, total $\text{SiO}_2 = 18.90\text{ ppb}$ (meets $\le 20\text{ ppb}$ limit); (b) Pure spray gives $30.8\text{ ppb}$ ($44.4\text{ kg/yr}$); contaminated spray spikes steam TDS to $629\text{ ppb}$ ($905.5\text{ kg/yr}$).

---

## 7. Self-checks

Work through each question on paper before opening the fold.

> [!question]- 1. Why do $\text{CaSO}_4$ and $\text{MgSO}_4$ form dense scale on the hottest furnace waterwall tubes rather than settling harmlessly in the mud drum?
> Calcium and magnesium sulfates exhibit **inverse solubility**: their solubility in water *decreases* as temperature rises. Where heat flux and wall temperature peak (the hottest furnace risers), the boundary layer becomes supersaturated first, and hard, low-conductivity scale deposits directly onto the metal surface.

> [!question]- 2. Why is a boiler feed tank heated to about $85\ ^\circ\text{C}$ when no pressurized deaerator is installed, and what two advantages does a pressurized deaerator add?
> Heating the feed tank to $\sim 85\ ^\circ\text{C}$ reduces the solubility of dissolved gases ($\text{O}_2$ and $\text{CO}_2$) by Henry's law. A pressurized deaerator goes further by (1) heating the water all the way to $T_{\text{sat}}(p_{\text{da}})$ so $p_{\text{O}_2} \to 0$ and residual $\text{O}_2$ drops to $\le 7\text{ ppb}$, and (2) maintaining shell pressure above atmospheric with a steam blanket over the water so air cannot leak in or be reabsorbed.

> [!question]- 3. Why does the boiler feed pump sit $10$ to $25\text{ m}$ below a pressurized deaerator storage tank?
> Water leaves the deaerator storage tank as a **saturated liquid** ($p_{\text{da}} = p_v$), so the pressure-head margin $(p_{\text{da}} - p_v)/(\rho g)$ is zero. Static elevation head $Z_{\text{da}}$ alone must supply $\text{NPSH}_R$, suction-line friction loss $h_{\text{loss}}$, and a transient pressure-decay margin so the water does not flash to vapor inside the pump impeller.

> [!question]- 4. Why is sodium sulfite ($\text{Na}_2\text{SO}_3$) replaced by hydrazine ($\text{N}_2\text{H}_4$) or volatile organic scavengers in boilers above $6.2\text{ MPa}$?
> Two reasons: (1) $\text{Na}_2\text{SO}_3$ converts into $\text{Na}_2\text{SO}_4$, adding dissolved solids that violate high-pressure drum TDS limits; and (2) above roughly $6.2\text{ MPa}$ ($278\ ^\circ\text{C}$), sulfite thermally decomposes into corrosive $\text{SO}_2$ and $\text{H}_2\text{S}$ gas that attacks the turbine and condensate lines. Hydrazine reacts to $\text{N}_2$ and $\text{H}_2\text{O}$, and adds zero dissolved solids.

> [!question]- 5. Distinguish between foaming, priming, and caustic embrittlement in terms of root cause.
> **Foaming** is a *chemical* problem (high TDS, alkalinity, suspended solids, or oil creating persistent froth on the drum surface). **Priming** is a *mechanical/operational* problem (sudden load swings, high water level, or uneven firing slinging water slugs into the steam header). **Caustic embrittlement** is *metallurgical/chemical* intergranular stress-corrosion cracking caused by concentrated free $\text{NaOH}$ at stressed crevices or riveted seams.

> [!question]- 6. A boiler generates $20{,}000\text{ kg/h}$ of steam. Feedwater TDS is $150\text{ ppm}$ and the drum TDS limit is $3{,}000\text{ ppm}$. What is the required continuous blowdown rate $\dot m_{bo}$?
> $\text{COC} = 3{,}000 / 150 = 20$, so $b = 1/20 = 5.0\%$ of *feedwater*. Because $20{,}000\text{ kg/h}$ is the *steam* rate (not feedwater), $\dot m_{bo} = \dot m_s / (\text{COC} - 1) = 20{,}000 / 19 = 1{,}052.6\text{ kg/h}$ (not $1{,}000\text{ kg/h}$).

> [!question]- 7. What happens to the enthalpy of blowdown water as it throttles from the drum into a blowdown flash tank, and where does the flash steam go?
> Throttling across the blowdown control valve is **isenthalpic** ($h_{f,\text{drum}} = h_{f,\text{fl}} + x_f h_{fg,\text{fl}}$). The resulting fraction $x_f$ flashes into pure, salt-free low-pressure steam routed straight to the deaerator to displace extraction or live steam.

> [!question]- 8. At $14\text{ MPa}$, upgrading drum chevron dryers cuts mechanical moisture carryover in half, yet steam silica barely drops. Why?
> At $14\text{ MPa}$, the silica vaporous distribution ratio $K_{\text{SiO}_2}$ is roughly $3.2\%$, far larger than mechanical moisture carryover ($m_c \approx 0.05\%$). Most silica leaves dissolved directly in the dry steam vapor, so reducing steam silica requires lowering **drum-water silica** (better demineralization or higher blowdown), and upgrading mechanical dryers alone will not bring steam silica under the limit.

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Spot the problem family in 10 seconds:**
   - *External RO / ion exchange:* check recovery $R = Q_p/Q_f$, salt rejection $\text{SR} = 1 - C_p/C_f$, and resin run length $t = \text{Capacity}/(Q_p C_p \times 10^{-3})$.
   - *Deaerator balance:* write $\dot m_c + \dot m_s = \dot m_{fw} + \dot m_v$ and $\dot m_c h_c + \dot m_s h_s = \dot m_{fw} h_{f,\text{da}} + \dot m_v h_{g,\text{da}}$; if vent loss is omitted, set $\dot m_v = 0$.
   - *Oxygen scavenger dosing:* use $7.88\text{ mg Na}_2\text{SO}_3/\text{mg O}_2$ or $1.00\text{ mg N}_2\text{H}_4/\text{mg O}_2$, then multiply by $(1 + \text{excess fraction})$.
   - *Blowdown sizing:* compute $\text{COC} = C_B/C_F$ for **every** given impurity and pick the **smallest COC** (largest $b$). Check whether the given flow is **feedwater** ($\dot m_{bo} = b\,\dot m_{fw}$) or **steam** ($\dot m_{bo} = \dot m_s/(\text{COC}-1)$).
   - *Blowdown flash recovery:* read $h_{f,\text{drum}}$, $h_{f,\text{fl}}$, and $h_{fg,\text{fl}}$ from steam tables, compute $x_f = (h_{f,\text{drum}} - h_{f,\text{fl}})/h_{fg,\text{fl}}$, then add $\dot Q_{\text{flash}}$ and $\dot Q_{\text{hx}}$.
   - *Steam carryover & attemperator:* add mechanical ($m_c C_B$) plus vaporous ($K C_B$), and blend spray water at $100\%$ carryover ($f_{\text{spray}} C_{\text{spray}}$).
2. **Run a 5-second sanity check:**
   - Deaerator extraction steam is normally $8\%$ to $18\%$ of feedwater; BFP elevation $Z_{\text{da}}$ is $8$ to $25\text{ m}$.
   - Flash steam fraction $x_f$ is typically $10\%$ to $30\%$ for industrial boilers ($1$ to $6\text{ MPa}$ flashing to $0.2$ to $0.4\text{ MPa}$).
   - Blowdown fuel penalty is typically $1\%$ to $5\%$ of boiler fuel; two-stage recovery recaptures $80\%$ to $95\%$ of it.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| RO recovery & salt rejection | $R = Q_p / Q_f$, $\quad \text{SR} = 1 - C_p / C_f$ | Dimensionless ($0$ to $1$) |
| RO brine concentration | $C_r = (Q_f C_f - Q_p C_p) / Q_r$ | $\text{mg/L}$ ($\text{ppm}$) |
| Resin bed run length | $t_{\text{run}} = (V_{\text{resin}} \cdot \text{Cap}) / (Q_p C_p \times 10^{-3})$ | $\text{h}$ ($\text{Cap}$ in $\text{kg CaCO}_3/\text{m}^3$) |
| Henry's law (gas solubility) | $C_i = k_H(T)\, p_i$ | $C_i \to 0$ as $T \to T_{\text{sat}}(p_{\text{da}})$ |
| Deaerator steam flow | $\dot m_s = \dfrac{\dot m_{fw}(h_{f,\text{da}} - h_c) + \dot m_v(h_{g,\text{da}} - h_c)}{h_s - h_c}$ | $\text{kg/s}$ or $\text{kg/h}$ |
| Deaerator BFP static head | $\text{NPSH}_A = Z_{\text{da}} - h_{\text{loss}} \ge \text{NPSH}_R + \Delta Z_{\text{margin}}$ | $\text{m}$ (saturated liquid: $p_{\text{da}} = p_v$) |
| Oxygen scavenger stoichiometry | $7.88\text{ mg Na}_2\text{SO}_3/\text{mg O}_2$; $\quad 1.00\text{ mg N}_2\text{H}_4/\text{mg O}_2$ | Multiply by $(1 + \text{excess})$ |
| Cycles of concentration (COC) | $\text{COC} = C_B / C_F = \dot m_{fw} / \dot m_{bo}$ | Governing: $\text{COC}_{\text{gov}} = \min(\text{COC}_i)$ |
| Blowdown from steam flow | $\dot m_{bo} = \dot m_s \dfrac{b}{1 - b} = \dfrac{\dot m_s}{\text{COC} - 1}$ | $b = C_F / C_B = 1/\text{COC}$ |
| Blowdown heat loss | $\dot Q_{bo} = \dot m_{bo}(h_{f,\text{drum}} - h_{fw})$ | $\text{kW}$ (divide $\text{kJ/h}$ by $3{,}600$) |
| Useful boiler efficiency | $\eta_{b,\text{useful}} = \dfrac{\dot m_s(h_s - h_{fw})}{\dot m_f Q_h}$ | Excludes unrecovered $\dot Q_{bo}$ |
| Flash tank steam fraction | $x_f = \dfrac{h_{f,\text{drum}} - h_{f,\text{fl}}}{h_{fg,\text{fl}}}$ | Isenthalpic throttling |
| Blowdown HX heat transfer | $\dot Q_{\text{hx}} = (1 - x_f)\dot m_{bo}(h_{f,\text{fl}} - h_{\text{drain,out}}) = \dot m_{mu} c_p \Delta T_{mu}$ | $\text{kW}$ |
| Mechanical + vaporous carryover | $C_{s,\text{total}} = m_c C_B + K C_B$ | $m_c$ moisture frac., $K$ dist. ratio |
| Attemperator spray blend | $C_{s,\text{final}} = (1 - f_{\text{spray}}) C_{s,\text{drum}} + f_{\text{spray}} C_{\text{spray}}$ | $100\%$ of spray solids enter steam |

---

## Appendix B. Board traps

1. **Multiplying $b = C_F/C_B$ by steam flow $\dot m_s$ instead of feedwater flow $\dot m_{fw}$.** $b = \dot m_{bo}/\dot m_{fw}$, not $\dot m_{bo}/\dot m_s$. When $\dot m_s$ is given, always use $\dot m_{bo} = \dot m_s / (\text{COC} - 1)$.
2. **Checking only TDS when silica or alkalinity is also given.** Always compute COC for every listed impurity and pick the *smallest* COC (largest blowdown rate).
3. **Confusing foaming with priming.** Foaming is a *chemical* surface froth (high TDS, alkalinity, oil); priming is a *mechanical/operational* slug carryover (sudden load swings, high water level).
4. **Assuming sodium-zeolite softening reduces TDS.** Zeolite only swaps $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ for $\text{Na}^{+}$; total dissolved solids stay nearly constant (slightly higher by molecular weight), so blowdown does not drop.
5. **Using sodium sulfite above $6.2\text{ MPa}$ ($900\text{ psig}$).** Above $\sim 278\ ^\circ\text{C}$, $\text{Na}_2\text{SO}_3$ breaks down into corrosive $\text{SO}_2$ and $\text{H}_2\text{S}$; switch to hydrazine or volatile organic scavengers.
6. **Forgetting that $p_{\text{da}} - p_v = 0$ in a deaerator NPSH check.** Water leaving a deaerator is saturated, so atmospheric or shell pressure contributes zero NPSH margin; static elevation $Z_{\text{da}}$ must carry the entire $\text{NPSH}_R + h_{\text{loss}}$.
7. **Reversing the boiler feedline valve order.** The **feed-stop valve** is closest to the boiler; the **feed-check valve** sits upstream of the stop valve (pump side).
8. **Performing intermittent bottom blowdown at full load.** Bottom blowdown is done at the boiler's **lightest load** so sludge has settled and waterwall circulation is not starved.
9. **Routing bottom blowdown into the continuous blowdown heat exchanger.** Sludge plugs HX tubes; bottom blowdown goes only to a vented blowdown tank.
10. **Testing hot, uncooled boiler water from the salinometer cock.** Uncooled water flashes to steam on pressure drop, artificially concentrating TDS and skewing pH. Always use a sample cooler.
11. **Assuming dry steam ($x = 1.0$) has zero silica carryover.** At high pressure ($> 4\text{ MPa}$), vaporous silica carryover dominates mechanical carryover by an order of magnitude.
12. **Ignoring attemperator spray-water purity.** Spray water bypasses the steam drum completely; $100\%$ of its dissolved solids enter the superheated steam and turbine.
13. **Forgetting the $10^{-3}$ unit conversion between $\text{mg/L}$ and $\text{kg/m}^3$.** Remember $1\text{ ppm} = 1\text{ mg/L} = 1\text{ g/m}^3 = 10^{-3}\text{ kg/m}^3 = 10^{-6}\text{ kg/kg}$.
14. **Using $\dot m_{bo}(h_{f,\text{drum}} - h_{f,\text{fl}})$ instead of $\dot m_{\text{flash}}(h_{g,\text{fl}} - h_{mu,\text{in}})$ for flash-steam energy credit.** Flash steam enters the deaerator at $h_{g,\text{fl}}$ and displaces steam heating cold make-up from $h_{mu,\text{in}}$.

---

## Appendix C. Source index

### Reference coverage

| Source | Pages / Sections | Topics covered in this pack |
|---|---|---|
| Woodruff, Lammers & Lammers, *Steam Plant Operation* (9e) | pp. 168-182, 425-482 | Feedline valves, blowdown hardware, scale conductivity, foaming/priming, deaerators, amines, sampling |
| ASME *Consensus Guidelines on Feedwater & Boiler Water Chemistry* | pp. 12-28 | Pressure-indexed feedwater & drum limits (Table 1), sulfite pressure ceiling, silica limits |
| EPRI *Cycle Chemistry Guidelines for Fossil Plants* | pp. 3-1 to 4-18 | Coordinated/congruent phosphate, AVT, OT, hydrogen damage, attemperator spray limits |
| Nag, *Power Plant Engineering* (4e) | pp. 318-340 | External treatment trains, deaerator heat balance, NPSH elevation, caustic embrittlement |
| El-Wakil, *Powerplant Technology* | pp. 172-196 | Condensate polishing, steam-drum cyclone/chevron internals, turbine blade deposits |
| Morse, *Power Plant Engineering* (3e) | pp. 492-518 | Inverse solubility of sulfates, hotwell-to-pump minimum elevation ($1{,}220\text{ mm}$) |
| PSME *Philippine Mechanical Engineering Code* | pp. 84-88 | Baseline feedwater hardness ($0$-$10\text{ ppm}$), alkalinity ($\text{pH } 10$-$11$), feed tank ($85\ ^\circ\text{C}$), blowdown tank |
| Cengel & Boles, *Thermodynamics* (7e) / IAPWS-IF97 | pp. 904-916 | Exact water and steam enthalpies for Worked Examples 2, 4, and 5 |
| [[Water and Environmental Chemistry]] | Sec. 2 | Prerequisite $\text{CaCO}_3$ equivalents, lime-soda, zeolite, basic blowdown and scavenging stoichiometry |
| [[Steam Generators (Boilers)]] | Sec. 4-6 | Prerequisite drum circulation, boiler efficiency $\eta_b$, blowdown enthalpy terms |

### Figure index

| Figure file | Section | Content |
|---|---|---|
| `bwt-01-external-treatment-trains.webp` | Section 1 | External makeup treatment trains by boiler pressure class |
| `bwt-02-deaerator-cutaway-balance.webp` | Section 2 | Pressurized spray-tray thermal deaerator cutaway, energy balance, and BFP elevation head |
| `bwt-03-internal-chemistry-corrosion-map.webp` | Section 3 | Carbon-steel corrosion vs. pH and coordinated phosphate-pH control map |
| `bwt-04-blowdown-rate-and-fuel-loss.webp` | Section 4 | Continuous blowdown rate and unrecovered thermal loss vs. Cycles of Concentration |
| `bwt-05-blowdown-heat-recovery-loop.webp` | Section 5 | Two-stage continuous blowdown heat recovery (flash tank + counterflow heat exchanger) |
| `bwt-06-drum-internals-and-silica-volatility.webp` | Section 6 | High-pressure steam drum internals and silica vaporous distribution ratio vs. pressure |
