---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Combustion Engineering
topic: "Combustion & flue gas analysis"
subtopic:
  - "Combustion chemistry & air requirements"
  - "Combustion products & pollution"
  - "Excess air & losses"
  - "Coal & solid fuels"
  - "Fuel oil tests & properties"
  - "Gaseous fuels"
concepts:
  - industrial-burners
  - flame-stabilization
  - turndown-ratio
  - fuel-oil-atomization
  - premix-and-nozzle-mix-burners
  - mechanical-stokers
  - pulverized-coal-firing
  - fluidized-bed-combustion
  - excess-air-control
  - burner-management-system
  - nox-scr-sncr
  - esp-deutsch-anderson
  - wet-limestone-fgd
  - ra-8749-emission-standards
sources:
  - "Labra, Power Plant Engineering (pp. 21-22, 45-46)"
  - "Capote & Mandawe, Industrial Plant Engineering (Ch. 8, pp. VIII-15 to VIII-18; p. 481)"
  - "ALCO Review Center, PIPE Book (Past ME Board Exam Elements, pp. 192-195)"
  - "Agulan, Lecture 2.3 Coal-Fired Power Plant Flue-Gas Treatment Slides 12-13"
  - "Republic Act No. 8749 (Philippine Clean Air Act of 1999, Section 19)"
  - "Combustion and Flue Gas Analysis (Prerequisite Pack)"
status: unread
board-subject: PIPE
tags:
  - me-review
  - pipe
  - combustion-engineering
  - reading-pack
needs:
  - "[[Combustion and Flue Gas Analysis]]"
---

# Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control

> [!abstract] Overview
> Stoichiometric equations tell you how much air a fuel needs on paper, but a boiler furnace only converts fuel energy into steam cleanly when hardware mixes fuel and air at the right rate, anchors the flame without blowing it out, and strips pollutants from the exhaust before the stack. This pack connects combustion chemistry to firing equipment across gas, liquid, and solid fuels, then follows the flue gas through particulate, $\text{NO}_x$, and $\text{SO}_x$ cleanup under Philippine Clean Air Act (RA 8749) limits.

**Sources.** Drawn from Labra (*Power Plant Engineering*, pp. 21 to 22 and 45 to 46), Capote and Mandawe (*Industrial Plant Engineering*, Chapter 8, pp. VIII-15 to VIII-18, and p. 481), ALCO Review Center (*PIPE Book*, Past ME Board Exam Elements, pp. 192 to 195), Agulan (Lecture 2.3 coal-plant flue-gas treatment slides), Republic Act No. 8749 (Section 19 National Emission Standards for Source Specific Air Pollutants), and the prerequisite pack [[Combustion and Flue Gas Analysis]].

**How to read this pack.** Read Sections 1 through 4 to see how physical phase (gas, liquid, or solid) dictates the burner or firing mechanism. Read Section 5 for combustion control and safety interlocks, then Sections 6 and 7 for emission chemistry, cleanup equipment sizing, and RA 8749 compliance. Work through the six numbered examples with a calculator, check your recall with Section 8, and use the Board-Exam Solving Guide for fast exam pattern matching.

**Assumed background.** You should already be comfortable with ultimate and proximate fuel analysis, theoretical and excess air calculations, higher and lower heating values, and dry flue-gas stoichiometry from [[Combustion and Flue Gas Analysis]]. Related plant context appears in [[Fuels and Their Properties]], [[Steam Generators (Boilers)]], [[Draft Systems and Chimneys]], and [[Steam Power Plant Layout]].

---

## 1. What an industrial burner must do

Burning fuel inside a closed boiler furnace is a rate problem, not just a chemistry problem. If fuel and air enter too slowly or poorly mixed, the flame smokes, deposits soot on waterwall tubes, and wastes chemical energy as carbon monoxide. If the mixture enters faster than the flame front can propagate back toward the nozzle, the flame detaches and blows out. Unburned fuel and air then accumulate inside the hot furnace as an explosive cloud. Every industrial burner therefore performs four mechanical jobs at once: metering fuel and air in the right ratio, preparing the fuel for rapid vaporization or devolatilization, creating controlled turbulence so oxygen reaches every fuel pocket, and anchoring a stable ignition zone across the boiler's full load range.

![[ce-burn-01-industrial-burner-anatomy.webp|560]]
*Figure 1. Cross-section of an industrial dual-fuel oil and gas burner showing the windbox, adjustable swirl air registers, central oil gun, gas spud ring, bluff-body diffuser, refractory quarl, pilot ignitor, flame scanner, and internal recirculation zone.*

The hardware in Figure 1 solves the stabilization problem through fluid mechanics. Forced-draft combustion air enters the windbox and passes through adjustable **air registers** (slanted louver vanes) that impart swirl around the burner axis. At the center, a **bluff-body diffuser** (impeller cone) sits just upstream of the diverging **refractory quarl** (burner throat). Together, the swirling annular air jet and the wake behind the diffuser generate a low-pressure core that pulls hot combustion products backward toward the nozzle tip. That **internal recirculation zone** continuously ignites fresh incoming fuel and air, keeping the flame anchored even when axial jet velocity is many times higher than laminar flame speed.

> [!info] Core Burner Performance Definitions
> - **Burner thermal input (firing rate, $\dot{Q}_{\text{in}}$):** Rate of chemical energy supplied by the fuel, $\dot{Q}_{\text{in}} = \dot{m}_f \cdot \text{HHV}$ (or $\text{LHV}$ when specified), in $\text{kW}$ or $\text{MW}$.
> - **Turndown ratio ($\text{TDR}$):** Ratio of maximum continuous firing rate to minimum stable firing rate without flame loss, excessive CO, or poor atomization:
> $$ \text{TDR} = \frac{\dot{Q}_{\text{max}}}{\dot{Q}_{\text{min}}} = \frac{\dot{m}_{f,\text{max}}}{\dot{m}_{f,\text{min}}} $$
> - **Furnace volumetric heat release rate ($\text{FVHRR}$):** Total fuel heat input divided by active furnace volume, $\dot{Q}_{\text{in}} / V_f$, in $\text{kW/m}^3$. Excessive $\text{FVHRR}$ causes flame impingement on waterwalls along with slagging and high thermal $\text{NO}_x$.

> [!tip] Quick fact
> A high turndown ratio lets a boiler follow low plant steam demand smoothly without repeated burner start-stop cycling. Each stop-start cycle requires a full air purge that cools the furnace and wastes fuel. Typical turndown ranges are 3:1 to 4:1 for simple pressure-jet oil burners, 8:1 to 10:1 for steam-atomized oil or industrial nozzle-mix gas burners, and about 2:1 to 3:1 per pulverized-coal mill.

> [!example] Worked Example 1: Burner Thermal Rating, Turndown, and Bunker C Preheater Load
> A packaged water-tube industrial boiler produces $12{,}000\text{ kg/h}$ of dry saturated steam at $1.0\text{ MPa}$ ($h_g = 2{,}784.8\text{ kJ/kg}$) from feedwater at $100\ ^\circ\text{C}$ ($h_f = 419.04\text{ kJ/kg}$) with a boiler thermal efficiency of $84\%$. It fires Grade 6 fuel oil (Bunker C) having $\text{HHV} = 42{,}500\text{ kJ/kg}$ and $c_p = 2.05\text{ kJ}/(\text{kg}\cdot\text{K})$. The burner must modulate stably down to $25\%$ of full load. Before atomization, the oil is preheated from $40\ ^\circ\text{C}$ to $115\ ^\circ\text{C}$ in a steam-coil heater using dry saturated heating steam with $h_{fg} = 2{,}108.5\text{ kJ/kg}$ at $95\%$ heater efficiency. Find: (a) full-load burner thermal input and fuel flow rate, (b) minimum firing rate and required turndown ratio, and (c) heating steam mass flow rate required by the oil preheater at full load.
>
> **Solution.**
> 1. Convert steam flow to $\text{kg/s}$ and compute boiler heat output:
> $$ \dot{m}_s = \frac{12{,}000}{3{,}600} = 3.3333\text{ kg/s} $$
> $$ \dot{Q}_{\text{out}} = \dot{m}_s (h_g - h_f) = 3.3333 (2{,}784.8 - 419.04) = 7{,}885.87\text{ kW} $$
> 2. Compute full-load burner thermal input and fuel mass flow rate:
> $$ \dot{Q}_{\text{in}} = \frac{\dot{Q}_{\text{out}}}{\eta_b} = \frac{7{,}885.87}{0.84} = 9{,}387.94\text{ kW} = 9.388\text{ MW} $$
> $$ \dot{m}_{f,\text{max}} = \frac{\dot{Q}_{\text{in}}}{\text{HHV}} = \frac{9{,}387.94}{42{,}500} = 0.22089\text{ kg/s} = 795.21\text{ kg/h} $$
> 3. Compute minimum firing rate at $25\%$ load and turndown ratio:
> $$ \dot{Q}_{\text{min}} = 0.25 (9{,}387.94) = 2{,}346.98\text{ kW}, \quad \dot{m}_{f,\text{min}} = 0.25 (795.21) = 198.80\text{ kg/h} $$
> $$ \text{TDR} = \frac{\dot{Q}_{\text{in}}}{\dot{Q}_{\text{min}}} = \frac{1}{0.25} = 4.0:1 $$
> 4. Compute oil preheater heat duty and required heating steam at full load:
> $$ \dot{Q}_{\text{pre}} = \dot{m}_{f,\text{max}} c_p (T_2 - T_1) = 0.22089 (2.05)(115 - 40) = 33.96\text{ kW} $$
> $$ \dot{m}_{\text{steam,pre}} = \frac{\dot{Q}_{\text{pre}}}{\eta_{\text{pre}} h_{fg}} = \frac{33.96}{0.95 (2{,}108.5)} = 0.01696\text{ kg/s} = 61.04\text{ kg/h} $$
>
> > [!success] Answer
> > (a) $\dot{Q}_{\text{in}} = 9.388\text{ MW}$, $\dot{m}_{f,\text{max}} = 795.2\text{ kg/h}$; (b) $\dot{Q}_{\text{min}} = 2.347\text{ MW}$ ($198.8\text{ kg/h}$), $\text{TDR} = 4.0:1$; (c) $\dot{m}_{\text{steam,pre}} = 61.0\text{ kg/h}$ (about $0.51\%$ of boiler steam output).

---

## 2. Liquid-fuel firing systems and atomization

Liquid fuel oil does not burn as a liquid pool; only fuel vapor reacts with oxygen. To vaporize fuel oil in a fraction of a second inside a furnace, an oil burner must shatter the liquid stream into millions of microscopic droplets (typically $50$ to $150\ \mu\text{m}$ in diameter) so total surface area multiplies by thousands of times. That breakup process is **atomization**. Because surface tension and viscous shear resist droplet breakup, kinematic viscosity at the burner tip is the controlling physical variable.

Commercial fuel oils are graded by viscosity and distillation cut (Labra, *Power Plant Engineering*, p. 22):

| Oil Grade | Fuel Class | Preheating Required? | Typical Application |
| :--- | :--- | :--- | :--- |
| **Grade 1** | Light distillate (kerosene-like) | No | Vaporizing pot-type burners and small heaters |
| **Grade 2** | Distillate (diesel / heating oil) | No | Domestic heating, commercial boilers, standby ignitors |
| **Grade 4** | Heavy distillate / light blend | No (in most installations) | Medium commercial and industrial burners |
| **Grade 5** | Light residual oil | Yes (moderate preheat) | Industrial steam boilers |
| **Grade 6** | Heavy residual (Bunker C / HFO) | Yes ($100$ to $130\ ^\circ\text{C}$) | Large industrial and utility power boilers |

![[ce-burn-02-oil-viscosity-atomization.webp|560]]
*Figure 2. (A) Kinematic viscosity versus temperature for commercial fuel oil grades showing the pumping limit and target atomizing viscosity band (15 to 30 cSt). (B) Operating principle and turndown comparison of pressure-jet, twin-fluid, and rotary-cup oil atomizers.*

As Figure 2A shows, cold Grade 6 (Bunker C) oil is thick enough to stall pumps. Steam or electric tank heaters first warm it to around $40$ to $60\ ^\circ\text{C}$ for pumping, and burner-front preheaters then raise it to **$100$ to $130\ ^\circ\text{C}$** ([[Combustion and Flue Gas Analysis]], Section 10) so viscosity drops into the target atomizing window of roughly **$15$ to $30\text{ cSt}$** (about $75$ to $150\text{ SSU}$). Heating too little produces coarse droplets that fall onto the furnace floor as coke or leave as black smoke; overheating above the flash or vapor-lock threshold causes vapor pockets in the oil gun, erratic flame pulsation, and carbon coking inside the nozzle passages.

Three main atomizer designs serve industrial boilers (Figure 2B):

1. **Pressure-jet (mechanical) atomizer.** A high-pressure pump forces oil at $0.7$ to $2.0\text{ MPa}$ through tangential slots into a swirl chamber and out a small orifice to form a hollow conical film that breaks into droplets. Because flow varies with $\sqrt{\Delta P}$, cutting flow to one-third drops supply pressure to one-ninth and ruins spray quality. A **simplex** pressure-jet burner therefore has narrow turndown (~3:1). Adding a **return-flow (spill-back)** line keeps swirl-chamber pressure high at low load and extends turndown to roughly 6:1.
2. **Twin-fluid (steam- or air-atomizing) burner.** High-velocity dry saturated steam (typically $0.5$ to $1.0\text{ MPa}$; it consumes roughly $0.5\%$ to $1.5\%$ of boiler steam output) or compressed air shears the oil stream inside a mixing chamber or at the nozzle tip. Because atomizing energy comes from the auxiliary fluid rather than oil pressure alone, spray quality stays fine down to low oil flow, giving **8:1 to 10:1 turndown** and making steam atomizers the standard choice for heavy Bunker C boilers.
3. **Rotary-cup atomizer.** Oil flows onto the inner wall of a horizontal tapered cup spinning at $3{,}000$ to $6{,}000\text{ rpm}$. Centrifugal force spreads the oil into a thin film and flings it off the rim into a surrounding stream of primary air. Rotary-cup burners tolerate higher oil viscosities and dirtier fuels than fine-orifice pressure jets, though carbon buildup on the cup rim degrades the spray pattern; cleaning the cup on a rotary-cup burner is routine **preventive maintenance** (ALCO *PIPE Book*, Past ME Board Exam Element 205, Apr 1998).

> [!tip] Quick fact
> An **atomizer** belongs strictly to liquid-fuel (oil) burners. On the ME Board Exam (ALCO *PIPE Book*, Element 209, Apr 1998), the question *"Which is not a main part of a typical coal burner?"* has **atomizer** as the answer; a coal burner's main parts are its air registers, coal-air nozzle, and ignitor.

---

## 3. Gaseous-fuel firing systems and orifice sizing

Natural gas (mostly $\text{CH}_4$) and liquefied petroleum gas (propane $\text{C}_3\text{H}_8$ and butane $\text{C}_4\text{H}_{10}$) arrive already in the vapor phase, so gas burners skip preheating and atomization. The engineering challenge shifts to **how and where fuel mixes with air**, which determines both flame stability and explosion safety.

- **Premix burners** blend fuel gas and combustion air upstream of the burner ports in a mixing tube or venturi inspirator. Mixing is intimate, producing a short, compact, intense blue flame with low excess air ($5\%$ to $10\%$). The limitation is **flashback**: if flow velocity through the burner ports falls below the mixture's turbulent flame speed at low load, the flame can propagate backward into the mixing manifold and detonate. Premix burners therefore use narrow port arrays or flame arrestors and are mainly found in small to medium process heaters and package units.
- **Nozzle-mix (diffusion) burners** keep fuel gas and combustion air in separate passages right up to the burner throat (as in the gas spud ring of Figure 1). Mixing occurs inside the furnace quarl. Because no flammable mixture exists inside the burner body, **flashback is physically impossible**. Nozzle-mix burners achieve wide turndown (10:1 or better), accept preheated combustion air without auto-ignition inside the windbox, and dominate large industrial and utility boilers.

Two opposite stability limits bound every gas burner's operating envelope:

- **Flashback** occurs when jet velocity drops below flame speed in a premixed stream and pulls the flame upstream into the burner hardware.
- **Lift-off and blow-off** occur when jet velocity exceeds the local flame speed at the stabilization zone, which detaches the flame from the burner port and extinguishes it.

When sizing gas burner orifices or comparing interchangeable fuel gases, incompressible orifice flow governs subsonic gas ports ($\Delta P / P_{\text{up}} < 0.2$):

$$ \dot{m}_g = C_d A_{\text{orif}} \sqrt{2 \rho_{\text{up}} \Delta P} $$

where $C_d$ is the orifice discharge coefficient (typically $0.65$ to $0.85$), $A_{\text{orif}}$ is total port area ($\text{m}^2$), $\rho_{\text{up}} = P_{\text{up}} / (R_g T)$ is upstream gas density ($\text{kg/m}^3$), and $\Delta P$ is pressure drop across the gas ports ($\text{Pa}$). Because mass flow scales with $\sqrt{\rho}$, two different fuel gases deliver the same thermal input through the same orifice at the same supply pressure when their **Wobbe Index** $W_I = \text{HHV}_v / \sqrt{\text{SG}}$ matches.

> [!example] Worked Example 2: Natural Gas Burner Orifice Area and Combustion Air Flow
> A nozzle-mix industrial gas burner fires pure methane ($\text{CH}_4$, $M = 16.04\text{ kg/kmol}$, $\text{LHV} = 50{,}020\text{ kJ/kg}$) at a thermal input of $2{,}500\text{ kW}$ based on $\text{LHV}$. Gas enters the burner manifold at $25\ ^\circ\text{C}$ and gauge pressure $15\text{ kPa}$ above a furnace at atmospheric pressure ($101.325\text{ kPa}$), so $\Delta P = 15\text{ kPa}$. The gas spud ring has discharge coefficient $C_d = 0.78$ and $8$ identical circular ports. The burner operates with $10\%$ excess air supplied at $25\ ^\circ\text{C}$ and $101.325\text{ kPa}$ ($R_{\text{air}} = 0.287\text{ kJ}/(\text{kg}\cdot\text{K})$). Find: (a) fuel gas mass flow rate, (b) total orifice area and diameter of each port, and (c) actual combustion air volumetric flow rate.
>
> **Solution.**
> 1. Fuel gas mass flow rate:
> $$ \dot{m}_g = \frac{\dot{Q}}{\text{LHV}} = \frac{2{,}500}{50{,}020} = 0.04998\text{ kg/s} = 179.93\text{ kg/h} $$
> 2. Upstream gas density at $P_{\text{up}} = 101.325 + 15 = 116.325\text{ kPa}$ and $T = 298.15\text{ K}$:
> $$ R_g = \frac{8.3145}{16.04} = 0.51836\text{ kJ}/(\text{kg}\cdot\text{K}), \quad \rho_{\text{up}} = \frac{116.325}{0.51836 (298.15)} = 0.7527\text{ kg/m}^3 $$
> 3. Total orifice area and individual port diameter ($\Delta P = 15{,}000\text{ Pa}$):
> $$ A_{\text{orif}} = \frac{\dot{m}_g}{C_d \sqrt{2 \rho_{\text{up}} \Delta P}} = \frac{0.04998}{0.78 \sqrt{2 (0.7527)(15{,}000)}} = 4.264 \times 10^{-4}\text{ m}^2 = 426.4\text{ mm}^2 $$
> $$ A_1 = \frac{426.42}{8} = 53.30\text{ mm}^2, \quad d_1 = \sqrt{\frac{4 A_1}{\pi}} = \sqrt{\frac{4(53.30)}{\pi}} = 8.24\text{ mm} $$
> 4. Theoretical and actual air-fuel ratio for $\text{CH}_4 + 2(\text{O}_2 + 3.76\text{N}_2) \to \text{CO}_2 + 2\text{H}_2\text{O} + 7.52\text{N}_2$:
> $$ (A/F)_t = \frac{2 (32 + 3.76 \times 28.013)}{16.04} = 17.117\text{ kg air/kg fuel} $$
> $$ (A/F)_a = 1.10 (17.117) = 18.829\text{ kg air/kg fuel} $$
> 5. Air mass flow and volumetric flow at $25\ ^\circ\text{C}$, $101.325\text{ kPa}$:
> $$ \dot{m}_{\text{air}} = 18.829 (0.04998) = 0.9411\text{ kg/s}, \quad \rho_{\text{air}} = \frac{101.325}{0.287 (298.15)} = 1.1841\text{ kg/m}^3 $$
> $$ \dot{V}_{\text{air}} = \frac{0.9411}{1.1841} = 0.7947\text{ m}^3\text{/s} = 2{,}861\text{ m}^3\text{/h} $$
>
> > [!success] Answer
> > (a) $\dot{m}_g = 0.0500\text{ kg/s}$ ($179.9\text{ kg/h}$); (b) $A_{\text{orif}} = 426.4\text{ mm}^2$ ($d_1 = 8.24\text{ mm}$ per port across $8$ ports); (c) $\dot{V}_{\text{air}} = 0.795\text{ m}^3\text{/s}$ ($2{,}861\text{ m}^3\text{/h}$).

---

## 4. Solid-fuel firing systems

Solid fuels (coal, wood waste, bagasse, rice husk) contain moisture, volatile hydrocarbons, fixed carbon, and non-combustible ash. Unlike gases or atomized oils, solid particles burn in two distinct stages: rapid release and gas-phase burning of volatiles, followed by slow surface oxidation of the remaining solid char. How fast a boiler can release heat from coal depends on particle size and how oxygen contacts that char. Four major solid-fuel firing families span the particle-size spectrum from coarse lumps down to fine powder.

![[ce-burn-03-stoker-and-pc-firing.webp|560]]
*Figure 3. Solid-fuel firing regimes: (A) mechanical stoker burning lump coal on a moving grate with underfire and overfire air, (B) direct-fired pulverized-coal system with raw-coal bunker, feeder, pulverizer mill, and suspension flame, and (C) top-down plan view of corner/tangential firing forming a central rotating fireball.*

### 4.1 Mechanical Stokers (Bed Firing)

Stokers burn crushed or lump coal (typically $6$ to $50\text{ mm}$) supported on a grate (Figure 3A). They suit small to medium industrial boilers (up to roughly $100$ to $150\text{ t/h}$ of steam) and biomass boilers because they require no expensive coal pulverizers.

- **Chain-grate and traveling-grate stokers** carry a uniform coal bed slowly across the furnace like a conveyor belt. Coal dries, devolatilizes, burns out, and dumps ash off the rear end with minimal disturbance. This steady bed suits free-burning non-caking coals.
- **Spreader stokers** use mechanical rotors or pneumatic jets to fling coal uniformly over a traveling or vibrating grate. Fine particles burn in suspension while larger lumps fall onto the grate and burn in a thin bed. Because the fuel inventory on the grate is thin, spreader stokers respond faster to load swings than chain grates, though they carry more fly ash out of the furnace.
- **Underfeed stokers** push fresh coal upward from below the burning zone using a screw or ram retort. Volatiles rise through the incandescent char bed and burn smokelessly, making underfeed stokers suitable for caking bituminous coals in smaller boilers.

In all stokers, **underfire air** passes upward through grate openings to cool the metal bars and oxidize the char bed, while **overfire air** jets enter above the bed at high velocity to mix and burn rising volatiles and CO. Because air must penetrate a solid bed, stokers need higher excess air ($25\%$ to $40\%$) than suspension burners.

Three standard metrics evaluate stoker furnace loading and grate performance (Labra, *Power Plant Engineering*, pp. 45 to 46):

$$ \text{GHRR} = \frac{\dot{m}_f \cdot \text{HHV}}{A_g}, \qquad \text{FVHRR} = \frac{\dot{m}_f \cdot \text{HHV}}{V_f} $$

$$ e_{\text{grate}} = 1 - \frac{m_c Q_c}{\text{HHV}} $$

where $A_g$ is projected grate area ($\text{m}^2$), $V_f$ is furnace volume ($\text{m}^3$), $m_c$ is the mass of unburned carbon in the refuse per kg of coal fired, and $Q_c \approx 32{,}780\text{ kJ/kg}$ (or $33{,}820\text{ kJ/kg}$ depending on textbook carbon heating value) is the heating value of carbon. Notice the distinction Labra (p. 46) and ALCO (*PIPE Book*, Element 217, Apr 1998) emphasize between **grate efficiency** (fraction of fuel energy released on the grate without being lost as unburned carbon in ash), **boiler and furnace efficiency** $e_{bf} = \dot{m}_s(h_s - h_f)/(\dot{m}_f \text{HHV} - \dot{m}_{\text{ash}} Q_{\text{ash}})$, and overall **boiler efficiency** $e_{bo} = \dot{m}_s(h_s - h_f)/(\dot{m}_f \text{HHV})$, which measures the boiler's overall ability to transfer fuel heat to water and steam.

> [!example] Worked Example 3: Stoker Grate Heat Release, Furnace Volumetric Heat Release, and Grate Efficiency
> A spreader-stoker industrial boiler burns $1{,}800\text{ kg/h}$ of bituminous coal ($\text{HHV} = 27{,}500\text{ kJ/kg}$, ash content $12\%$ by mass) on a traveling grate with projected area $A_g = 12.0\text{ m}^2$ inside a furnace of volume $V_f = 65.0\text{ m}^3$. Dry ash-pit refuse sampled from the grate contains $18\%$ unburned carbon by mass (take $Q_c = 32{,}780\text{ kJ/kg}$). Calculate: (a) grate heat release rate ($\text{GHRR}$), (b) furnace volumetric heat release rate ($\text{FVHRR}$), and (c) grate efficiency.
>
> **Solution.**
> 1. Fuel mass flow and heat release rate:
> $$ \dot{m}_f = \frac{1{,}800}{3{,}600} = 0.500\text{ kg/s}, \quad \dot{Q}_f = \dot{m}_f \cdot \text{HHV} = 0.500 (27{,}500) = 13{,}750\text{ kW} $$
> 2. Grate and furnace volumetric heat release rates:
> $$ \text{GHRR} = \frac{13{,}750}{12.0} = 1{,}145.8\text{ kW/m}^2 = 1.146\text{ MW/m}^2 $$
> $$ \text{FVHRR} = \frac{13{,}750}{65.0} = 211.5\text{ kW/m}^3 $$
> 3. Mass of refuse and unburned carbon per kg of coal fired (using an ash balance, since mineral ash is conserved and makes up $1 - 0.18 = 82\%$ of the refuse):
> $$ m_{\text{refuse}} = \frac{0.12}{1 - 0.18} = 0.14634\text{ kg refuse/kg coal} $$
> $$ m_c = 0.18 (0.14634) = 0.02634\text{ kg C/kg coal} $$
> 4. Grate efficiency:
> $$ e_{\text{grate}} = 1 - \frac{0.02634 (32{,}780)}{27{,}500} = 1 - 0.03140 = 0.9686 = 96.86\% $$
>
> > [!success] Answer
> > (a) $\text{GHRR} = 1.146\text{ MW/m}^2$; (b) $\text{FVHRR} = 211.5\text{ kW/m}^3$; (c) $e_{\text{grate}} = 96.86\%$.

### 4.2 Pulverized-Coal (PC) Firing Systems

Above roughly $50\text{ MW}$ electrical output, grates become impractically large. Utility boilers instead grind coal into fine powder so that **$70\%$ to $80\%$ passes a 200-mesh ($75\ \mu\text{m}$) sieve** ([[Combustion and Flue Gas Analysis]], Section 10). Ground that fine, coal behaves aerodynamically like a gas-solid cloud and burns completely in suspension within $1$ to $2\text{ seconds}$ at $15\%$ to $25\%$ excess air.

Pulverizer mills fall into three mechanical classes based on speed:
- **Low-speed ball (tube) mills:** Rotating horizontal drums filled with steel balls; rugged and tolerant of abrasive, hard coals, though heavy and high in auxiliary power at part load.
- **Medium-speed bowl-and-roller or ball-and-race mills:** Spring-loaded rollers or balls crush coal on a rotating grinding table; the standard workhorse for modern utility boilers because of lower power consumption and fast load response.
- **High-speed impact (hammer) mills:** Beater wheels shatter soft, high-moisture lignites and sub-bituminous coals.

Two system layouts link the mills to the furnace:
- **Direct-fired (unit) system (Figure 3B):** Raw coal feeds from the bunker into the pulverizer, where hot **primary air** ($20\%$ to $25\%$ of total combustion air) simultaneously dries the coal and sweeps the ground powder directly to the burners. **Secondary air** ($75\%$ to $80\%$) enters through the burner windbox registers. Almost all modern utility boilers use direct firing because it eliminates the explosion hazard of storing dry coal dust.
- **Bin (storage) system:** Pulverized coal is separated in a cyclone, stored in a central bin, and metered to burners independently of mill operation. Rarely built today due to higher cost and spontaneous-combustion risk in stored coal dust.

Coal grindability is rated by the **Hardgrove Grindability Index (HGI)**. Higher HGI means softer, easier-to-grind coal (base reference $\text{HGI} = 50$); lower HGI reduces a mill's actual throughput below its nameplate rating and requires a capacity derating factor.

Labra (*Power Plant Engineering*, p. 21) classifies four burner arrangements for pulverized-coal furnaces:
1. **Vertical firing:** Burners in a furnace arch fire downward in a long U-shaped flame path, giving long residence time for low-volatile coals (anthracite and semi-anthracite).
2. **Impact firing:** Burners fire downward against the furnace floor to form a molten slag pool (wet-bottom slagging furnace).
3. **Horizontal (wall) firing:** Turbulent circular burners mounted in the front wall (or opposed front and rear walls) create intense local mixing.
4. **Corner (tangential) firing (Figure 3C):** Multi-level coal and air nozzles in all four furnace corners aim tangent to an imaginary horizontal circle at the furnace center, creating a single rotating central fireball and *"making the furnace the burner in effect"* (Labra, p. 21). Tilting the corner nozzles up or down also helps regulate superheater and reheater steam temperatures.

> [!example] Worked Example 4: Pulverizer Mill Sizing and Primary/Secondary Air Split
> A $150\text{ MW}$ pulverized-coal power unit operates at an overall plant thermal efficiency of $36\%$ burning sub-bituminous coal with $\text{HHV} = 22{,}000\text{ kJ/kg}$ and actual air-fuel ratio $(A/F)_a = 9.6\text{ kg air/kg coal}$. Each medium-speed bowl mill is rated at $25\text{ t/h}$ at standard $\text{HGI} = 50$, but the plant's harder coal ($\text{HGI} = 45$) imposes a capacity derating factor of $0.92$. Primary air accounts for $22\%$ of total combustion air. Determine: (a) full-load coal firing rate, (b) number of mills required in service plus one standby mill, and (c) total combustion air, primary air (with primary-air-to-coal mass ratio), and secondary air flow rates.
>
> **Solution.**
> 1. Full-load furnace heat input and coal mass flow rate:
> $$ \dot{Q}_f = \frac{P_{\text{net}}}{\eta_o} = \frac{150{,}000}{0.36} = 416{,}667\text{ kW} $$
> $$ \dot{m}_f = \frac{416{,}667}{22{,}000} = 18.939\text{ kg/s} = 68.18\text{ t/h} $$
> 2. Derated mill capacity and mill count:
> $$ C_{\text{derated}} = 25 \times 0.92 = 23.00\text{ t/h per mill} $$
> $$ N_{\text{run}} = \left\lceil \frac{68.18}{23.00} \right\rceil = \lceil 2.964 \rceil = 3\text{ mills running} $$
> Including $1$ standby mill for maintenance gives **$4$ mills total** (each running mill carries $68.18 / 3 = 22.73\text{ t/h}$, or $98.8\%$ of derated capacity).
> 3. Total, primary, and secondary combustion air flows:
> $$ \dot{m}_{\text{air,tot}} = (A/F)_a \dot{m}_f = 9.6 (18.939) = 181.82\text{ kg/s} $$
> $$ \dot{m}_{\text{PA}} = 0.22 (181.82) = 40.00\text{ kg/s}, \quad \frac{\dot{m}_{\text{PA}}}{\dot{m}_f} = \frac{40.00}{18.939} = 2.11\text{ kg PA/kg coal} $$
> $$ \dot{m}_{\text{SA}} = 181.82 - 40.00 = 141.82\text{ kg/s} $$
>
> > [!success] Answer
> > (a) $\dot{m}_f = 18.94\text{ kg/s}$ ($68.18\text{ t/h}$); (b) $3$ running mills + $1$ standby = $4$ mills installed; (c) $\dot{m}_{\text{air,tot}} = 181.8\text{ kg/s}$, $\dot{m}_{\text{PA}} = 40.0\text{ kg/s}$ ($2.11\text{ kg PA/kg coal}$), $\dot{m}_{\text{SA}} = 141.8\text{ kg/s}$.

### 4.3 Cyclone furnaces, fluidized-bed boilers (BFB/CFB), and biomass

- **Cyclone furnaces** burn coarsely crushed coal ($< 6\text{ mm}$) in a water-cooled horizontal barrel lined with a molten slag layer. High-velocity tangential secondary air traps coal particles in the sticky slag where they burn at temperatures above $1{,}650\ ^\circ\text{C}$. About $70\%$ to $80\%$ of the coal ash drains out as liquid slag rather than fly ash. The severe penalty is very high **thermal $\text{NO}_x$**, which has largely phased out new cyclone installations.
- **Fluidized-bed combustion (BFB and CFB)** suspends crushed coal or biomass ($< 6$ to $12\text{ mm}$) inside a turbulent bed of hot sand, ash, and crushed limestone fluidized by upward primary air. In a **bubbling fluidized bed (BFB)**, solids stay in a dense lower bed; in a **circulating fluidized bed (CFB)**, higher gas velocities carry solids up through the furnace, capture them in a hot cyclone, and return them to the bed for longer carbon burnout. Both run at **$800$ to $900\ ^\circ\text{C}$** ([[Combustion and Flue Gas Analysis]], Section 10). That low, uniform temperature delivers two major environmental advantages at once: (1) thermal $\text{NO}_x$ formation is suppressed because peak temperature stays far below $1{,}500\ ^\circ\text{C}$, and (2) limestone ($\text{CaCO}_3$) fed directly into the bed calcines to $\text{CaO}$ and captures $\text{SO}_2$ in situ as solid $\text{CaSO}_4$, often removing $85\%$ to $95\%$ of $\text{SO}_2$ without a separate wet scrubber.
- **Wood and agricultural biomass firing** (bagasse, wood chips, rice husk) must handle high moisture ($30\%$ to $55\%$) and low bulk density. Labra (*Power Plant Engineering*, p. 22) notes three standard firing methods: burning in a moving bed on an inclined grate (drying zone followed by combustion zone), burning in suspension using spreader stokers, and burning in piles on flat pinhole or Dutch-oven grates.

| Firing System | Typical Fuel Size | Operating Temp. | Typical Excess Air | Key Strength / Key Trade-Off |
| :--- | :--- | :--- | :--- | :--- |
| **Mechanical Stoker** | $6$ to $50\text{ mm}$ lump | $1{,}100$ to $1{,}350\ ^\circ\text{C}$ | $25\%$ to $40\%$ | Simple, no mill; limited unit size & higher unburned C |
| **Pulverized Coal (PC)** | $70$ to $80\%$ $< 75\ \mu\text{m}$ | $1{,}350$ to $1{,}580\ ^\circ\text{C}$ | $15\%$ to $25\%$ | Scales to $1{,}000+\text{ MW}$, fast response; needs mills + ESP/FGD |
| **Cyclone Furnace** | $< 6\text{ mm}$ crushed | $> 1{,}650\ ^\circ\text{C}$ | $10\%$ to $15\%$ | Low fly ash (wet slag); very high thermal $\text{NO}_x$ |
| **Fluidized Bed (BFB/CFB)** | $< 6$ to $12\text{ mm}$ | $800$ to $900\ ^\circ\text{C}$ | $20\%$ to $25\%$ | Fuel-flexible, low $\text{NO}_x$, in-bed $\text{SO}_2$ capture; higher fan power |

---

## 5. Combustion control and burner management systems (BMS)

Running a burner at exact stoichiometric air ($0\%$ excess air) never works in a real furnace because imperfect mixing leaves fuel-rich pockets that form CO, unburned carbon, and soot. Yet supplying too much excess air drags extra nitrogen and oxygen through the furnace, heating them to stack temperature and throwing that sensible heat out the chimney. Optimal combustion sits at the minimum of the sum of those two opposing losses.

![[ce-burn-04-excess-air-loss-curve.webp|560]]
*Figure 4. Boiler combustion losses (incomplete combustion loss plus dry flue-gas sensible heat loss) versus excess air percentage, showing the minimum total-loss point and typical operating excess-air bands for gas, oil, pulverized coal, and stokers.*

Figure 4 explains why modern plants continuously trim combustion air using an in-situ zirconia **$\text{O}_2$ analyzer** (and often a CO monitor) in the flue-gas duct. Because flue-gas $\text{O}_2$ rises almost linearly with excess air regardless of fuel type, $\text{O}_2$ trim control holds the boiler just above the CO breakthrough knee: roughly $1\%$ to $2\%$ $\text{O}_2$ for gas ($5\%$ to $10\%$ excess air), $2\%$ to $3\%$ $\text{O}_2$ for oil ($10\%$ to $15\%$ excess air), $3\%$ to $4.5\%$ $\text{O}_2$ for pulverized coal ($15\%$ to $25\%$ excess air), and $5\%$ to $7\%$ $\text{O}_2$ for stokers ($25\%$ to $40\%$ excess air). As a classic board-exam benchmark, flue gas from an efficiently fired industrial boiler contains roughly **$12\%$ $\text{CO}_2$** by dry volume (ALCO *PIPE Book*, Element 200, Apr 1998).

Two control architectures protect the boiler during load changes and start-up:

1. **Cross-limiting (lead-lag) combustion control.** When steam pressure drops and firing rate must increase, the controller increases **air flow first** and lets fuel follow; when firing rate decreases, it cuts **fuel first** and lets air follow. That simple rule prevents the furnace from ever going fuel-rich during a rapid load transient.
2. **Burner Management System (BMS).** Separate from the load controller, the BMS is a hardwired or safety-PLC interlock system governed by NFPA 85. Before any fuel valve can open, the BMS enforces a strict startup sequence: (a) **pre-purge** the furnace and gas passes with at least $25\%$ full-load airflow for at least $4$ furnace volume changes to clear any unburned gas, (b) verify drum level, draft, and fuel-pressure interlocks, (c) energize the **pilot ignitor** and prove pilot flame with a UV/IR **flame scanner**, (d) open the main fuel shutoff valves and prove the main flame within a short trial-for-ignition window (typically $5$ to $10\text{ s}$), and (e) trigger an immediate **Master Fuel Trip (MFT)** closing all safety shutoff valves if flame fails, fan draft is lost, or furnace pressure exceeds safe limits.

---

## 6. Pollutant formation and flue-gas emission control

Every fossil fuel puts three regulated pollutant families into boiler flue gas: **nitrogen oxides ($\text{NO}_x$)**, **particulate matter (fly ash and soot)**, and **sulfur oxides ($\text{SO}_x$, chiefly $\text{SO}_2$)**. Controlling them requires matching the physical or chemical removal mechanism to the temperature and chemistry of each pollutant.

### 6.1 Nitrogen oxides ($\text{NO}_x$) control

Boiler $\text{NO}_x$ (about $90\%$ to $95\%$ $\text{NO}$ and $5\%$ to $10\%$ $\text{NO}_2$) arises through three pathways:
- **Thermal $\text{NO}_x$ (Zeldovich mechanism):** Atmospheric $\text{N}_2$ and $\text{O}_2$ dissociate and combine at high flame temperatures. The rate is negligible below $1{,}300\ ^\circ\text{C}$ but surges exponentially **above $1{,}500\ ^\circ\text{C}$** ([[Combustion and Flue Gas Analysis]], Section 11).
- **Fuel $\text{NO}_x$:** Chemically bound nitrogen inside coal or heavy residual oil oxidizes during devolatilization and char burnout, even at lower temperatures. Fuel $\text{NO}_x$ often accounts for $50\%$ to $80\%$ of total $\text{NO}_x$ in coal boilers.
- **Prompt $\text{NO}_x$:** Hydrocarbon radicals react with $\text{N}_2$ in fuel-rich flame fronts; usually a minor fraction in industrial boilers.

![[ce-burn-05-nox-temperature-windows.webp|560]]
*Figure 5. (A) Exponential rise of thermal $\text{NO}_x$ above 1,500 °C compared with operating temperature zones of fluidized-bed, pulverized-coal, and cyclone furnaces. (B) Post-combustion $\text{NO}_x$ reduction efficiency versus flue-gas temperature for catalytic SCR (300 to 400 °C) and non-catalytic SNCR (850 to 1,100 °C).*

**Primary (in-furnace) $\text{NO}_x$ controls** lower peak flame temperature and starve the early flame zone of oxygen:
- **Low-$\text{NO}_x$ burners (LNB) and Overfire Air (OFA):** Stage combustion air so the primary flame zone runs slightly fuel-rich (converting fuel-bound nitrogen to harmless $\text{N}_2$ instead of $\text{NO}$), then inject remaining OFA higher in the furnace to finish CO burnout at a lower temperature.
- **Flue-Gas Recirculation (FGR):** Returns $10\%$ to $20\%$ of cooled flue gas to the burner windbox, diluting $\text{O}_2$ concentration and absorbing heat to cap peak flame temperature (highly effective on gas and light-oil boilers).

**Secondary (post-combustion) $\text{NO}_x$ controls** reduce $\text{NO}_x$ back to $\text{N}_2$ and $\text{H}_2\text{O}$ by injecting ammonia ($\text{NH}_3$) or urea ($\text{CO(NH}_2)_2$):

$$ 4\text{NO} + 4\text{NH}_3 + \text{O}_2 \longrightarrow 4\text{N}_2 + 6\text{H}_2\text{O} $$

- **Selective Catalytic Reduction (SCR):** Uses a vanadium-titanium ($\text{V}_2\text{O}_5/\text{TiO}_2$) honeycomb catalyst bed to run the reaction at **$300$ to $400\ ^\circ\text{C}$** and removes **$80\%$ to $90\%+$** of $\text{NO}_x$ (Figure 5B).
- **Selective Non-Catalytic Reduction (SNCR):** Injects $\text{NH}_3$ or urea directly into the upper furnace with no catalyst inside a narrow **$850$ to $1{,}100\ ^\circ\text{C}$** temperature window for **$30\%$ to $60\%$ removal**. Below $850\ ^\circ\text{C}$, the reaction stalls and unreacted ammonia escapes (**ammonia slip**); above $1{,}100\ ^\circ\text{C}$, ammonia oxidizes to form *additional* $\text{NO}$.

### 6.2 Particulate control

Capote and Mandawe (*Industrial Plant Engineering*, p. 481; see also [[Draft Systems and Chimneys]], Section 6) group flue-gas dust collectors by physical separation mechanism:

1. **Gravitational settling chambers:** Expand duct area so gas velocity drops below $3\text{ m/s}$ and coarse particles ($> 40$ to $50\ \mu\text{m}$) settle by gravity; low pressure drop but poor efficiency on fine fly ash.
2. **Inertial and cyclone separators:** Spin flue gas inside a cylindrical-conical shell so centrifugal force throws particles ($> 10\ \mu\text{m}$) to the wall; commonly used as pre-cleaners ahead of finer collectors or on stoker and biomass boilers.
3. **Wet (Venturi) scrubbers:** Accelerate gas through a throat where fine water droplets capture dust; handles sticky or hot gas and removes some acid gas, at the cost of high fan pressure drop and wastewater treatment.
4. **Electrostatic Precipitators (ESP):** High-voltage discharge electrodes ($40$ to $80\text{ kV}$ DC) create a corona that charges fly-ash particles, driving them onto grounded collector plates that are periodically rapped so dust falls into hoppers. ESPs achieve **$99\%$ to $99.9\%$** collection across fine particles with very low pressure drop ($100$ to $300\text{ Pa}$).
5. **Fabric filters (Baghouses):** Pass flue gas through woven or felted filter bags (fiberglass, PPS, or PTFE); the initial dust cake itself traps sub-micron $\text{PM}_{2.5}$ particles at **$99.5\%$ to $99.95\%$** efficiency regardless of ash electrical resistivity, at a higher pressure drop ($1.0$ to $1.8\text{ kPa}$) and a strict upper temperature limit (~$180$ to $260\ ^\circ\text{C}$ depending on fabric).

![[ce-burn-06-particulate-and-fgd-systems.webp|560]]
*Figure 6. (A) Particulate collection efficiency versus aerodynamic particle diameter for gravity chambers, cyclones, venturi scrubbers, ESPs, and fabric filters. (B) Counter-current wet limestone FGD absorber tower showing slurry sprays, mist eliminator, forced-oxidation sump, and gypsum bleed.*

For an ESP, collection efficiency follows the **Deutsch-Anderson equation**:

$$ \eta = 1 - \exp\!\left(-\frac{w A}{Q}\right) = 1 - \exp(-w \cdot \text{SCA}) $$

where $w$ is the effective particle migration velocity ($\text{m/s}$, typically $0.05$ to $0.12\text{ m/s}$), $A$ is total collector plate area ($\text{m}^2$), $Q$ is actual flue-gas volumetric flow rate at ESP temperature ($\text{m}^3\text{/s}$), and $\text{SCA} = A / Q$ is the **Specific Collection Area** in $\text{m}^2/(\text{m}^3/\text{s})$.

> [!example] Worked Example 5: ESP Collection Area, Deutsch-Anderson Efficiency, and Field-Trip Compliance Check
> A coal-fired boiler discharges $120\text{ m}^3\text{/s}$ of flue gas at $140\ ^\circ\text{C}$ and $101.325\text{ kPa}$ into a 4-field electrostatic precipitator. Inlet fly-ash loading is $18{,}000\text{ mg/Ncm}$, and the plant sits in an urban/industrial area subject to the Philippine RA 8749 particulate limit of $150\text{ mg/Ncm}$. Take effective migration velocity $w = 0.085\text{ m/s}$. Find: (a) required ESP collection efficiency, (b) required Specific Collection Area ($\text{SCA}$) and total collector plate area $A$, and (c) outlet particulate concentration if one of the four equal electrical fields trips offline.
>
> **Solution.**
> 1. Required collection efficiency (since inlet and outlet concentrations are both on the same $\text{Ncm}$ basis, $\eta = 1 - C_{\text{out}}/C_{\text{in}}$):
> $$ \eta_{\text{req}} = 1 - \frac{150}{18{,}000} = 1 - 0.008333 = 0.99167 = 99.17\% $$
> 2. Invert the Deutsch-Anderson equation for $\text{SCA}$ and plate area $A$ (using actual gas volume $Q = 120\text{ m}^3\text{/s}$ at $140\ ^\circ\text{C}$):
> $$ \text{SCA}_{\text{req}} = -\frac{\ln(1 - \eta_{\text{req}})}{w} = -\frac{\ln(0.008333)}{0.085} = \frac{4.7875}{0.085} = 56.32\text{ m}^2/(\text{m}^3/\text{s}) $$
> $$ A_{\text{req}} = \text{SCA}_{\text{req}} \cdot Q = 56.32 (120) = 6{,}759\text{ m}^2 $$
> 3. With $1$ of $4$ equal fields tripped, active plate area drops to $75\%$ ($\text{SCA}' = 0.75 \times 56.32 = 42.24\text{ m}^2/(\text{m}^3/\text{s})$):
> $$ \eta' = 1 - \exp(-0.085 \times 42.24) = 1 - \exp(-3.5906) = 0.97242 = 97.24\% $$
> $$ C_{\text{out}}' = (1 - 0.97242)(18{,}000) = 496.5\text{ mg/Ncm} $$
> Notice how sharply outlet dust jumps: losing $25\%$ of plate area more than triples outlet emissions from $150$ to $496.5\text{ mg/Ncm}$ and breaches the $150\text{ mg/Ncm}$ RA 8749 limit.
>
> > [!success] Answer
> > (a) $\eta_{\text{req}} = 99.17\%$; (b) $\text{SCA} = 56.3\text{ m}^2/(\text{m}^3/\text{s})$, $A = 6{,}759\text{ m}^2$; (c) $C_{\text{out}}' = 496.5\text{ mg/Ncm}$ (non-compliant; exceeds the $150\text{ mg/Ncm}$ limit).

### 6.3 Sulfur oxides ($\text{SO}_x$) and flue-gas desulfurization (FGD)

Burning sulfur-bearing coal or heavy residual oil oxidizes fuel sulfur to sulfur dioxide ($\text{SO}_2$), with a small fraction ($1\%$ to $3\%$) oxidizing further to $\text{SO}_3$ (which forms corrosive sulfuric acid mist if flue gas cools below its acid dew point). On the ME Board Exam (ALCO *PIPE Book*, Element 218, Apr 1998), the major air pollutant from burning fuel oils is **sulfur dioxide ($\text{SO}_2$)**.

In utility coal plants, **Wet Limestone Forced-Oxidation FGD** (Figure 6B) is the dominant $\text{SO}_2$ scrubber and removes **$90\%$ to $98\%$** of $\text{SO}_2$. Flue gas rises through a spray tower counter-current to a finely ground limestone ($\text{CaCO}_3$) slurry, while oxidation air bubbled into the bottom sump converts calcium sulfite into saleable wallboard-grade **gypsum** ($\text{CaSO}_4 \cdot 2\text{H}_2\text{O}$):

$$ \text{CaCO}_3 + \text{SO}_2 + \tfrac{1}{2}\text{O}_2 + 2\text{H}_2\text{O} \longrightarrow \text{CaSO}_4 \cdot 2\text{H}_2\text{O} + \text{CO}_2 $$

Because the gas contacts liquid slurry directly, clean flue gas leaves the wet FGD mist eliminator **saturated with water vapor at roughly $50\ ^\circ\text{C}$** (Agulan Lecture 2.3; [[Combustion and Flue Gas Analysis]], Section 11). Smaller industrial plants or water-scarce sites sometimes use **semi-dry (spray-dryer absorber, SDA)** FGD using lime slurry ($\text{Ca(OH)}_2$), which evaporates all water inside the vessel to yield a dry powder collected in a downstream baghouse at roughly $80\%$ to $90\%$ $\text{SO}_2$ removal.

> [!example] Worked Example 6: Wet Limestone FGD Sizing, Limestone Consumption, Gypsum Output, and RA 8749 Check
> A new coal-fired steam generator burns $20.0\text{ kg/s}$ ($72.0\text{ t/h}$) of coal containing $1.8\%$ sulfur by mass ($95\%$ of fuel sulfur converts to $\text{SO}_2$ in the flue gas) and produces $9.5\text{ Ncm}$ of dry flue gas per kg of coal. A wet limestone FGD unit removes $92\%$ of the $\text{SO}_2$ at a stoichiometric ratio $\text{Ca/S} = 1.05\text{ mol CaCO}_3/\text{mol SO}_2\text{ removed}$ using limestone of $92\%$ $\text{CaCO}_3$ purity. Molar masses: $\text{S} = 32$, $\text{SO}_2 = 64$, $\text{CaCO}_3 = 100$, $\text{CaSO}_4\cdot 2\text{H}_2\text{O} = 172\text{ kg/kmol}$. Determine: (a) uncontrolled and FGD-outlet $\text{SO}_2$ concentrations in $\text{mg/Ncm}$ against the RA 8749 new-source limit of $700\text{ mg/Ncm}$, (b) raw limestone feed rate in $\text{t/h}$, and (c) dry gypsum production rate in $\text{t/h}$.
>
> **Solution.**
> 1. Inlet $\text{SO}_2$ mass flow rate and flue-gas volumetric flow rate:
> $$ \dot{m}_{\text{S}} = 0.018 (20.0) = 0.360\text{ kg S/s} $$
> $$ \dot{m}_{\text{SO}_2,\text{in}} = 0.95 (0.360) \left(\frac{64}{32}\right) = 0.6840\text{ kg/s} $$
> $$ \dot{V}_g = 20.0 (9.5) = 190.0\text{ Ncm/s} $$
> 2. Uncontrolled and controlled $\text{SO}_2$ concentrations:
> $$ C_{\text{SO}_2,\text{in}} = \frac{0.6840 \times 10^6\text{ mg/s}}{190.0\text{ Ncm/s}} = 3{,}600\text{ mg/Ncm} $$
> $$ C_{\text{SO}_2,\text{out}} = (1 - 0.92)(3{,}600) = 288.0\text{ mg/Ncm} < 700\text{ mg/Ncm}\text{ (Compliant)} $$
> 3. Molar rate of $\text{SO}_2$ removed and raw limestone required:
> $$ \dot{n}_{\text{SO}_2,\text{rem}} = \frac{0.92 (0.6840)}{64} = 0.0098325\text{ kmol/s} $$
> $$ \dot{m}_{\text{CaCO}_3,\text{pure}} = 1.05 (0.0098325)(100) = 1.0324\text{ kg/s} $$
> $$ \dot{m}_{\text{limestone,raw}} = \frac{1.0324}{0.92} = 1.1222\text{ kg/s} = 4.04\text{ t/h} $$
> 4. Dry gypsum ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) produced ($1\text{ mol gypsum}$ per $1\text{ mol SO}_2$ removed):
> $$ \dot{m}_{\text{gypsum}} = 0.0098325 (172) = 1.6912\text{ kg/s} = 6.09\text{ t/h} $$
>
> > [!success] Answer
> > (a) Uncontrolled $\text{SO}_2 = 3{,}600\text{ mg/Ncm}$ (exceeds limit by $5.1\times$); controlled outlet $\text{SO}_2 = 288\text{ mg/Ncm}$ (passes the $700\text{ mg/Ncm}$ RA 8749 new-source limit); (b) raw limestone = $4.04\text{ t/h}$; (c) dry gypsum = $6.09\text{ t/h}$.

---

## 7. Coal-plant flue-gas train and RA 8749 emission limits

Flue-gas cleanup devices cannot be arranged in arbitrary order because each unit operates within a strict temperature and dust window. Putting a wet FGD upstream of an air preheater would destroy the preheater with moisture and rob the boiler of heat recovery; putting an SCR downstream of a wet scrubber would require expensive gas reheating back up to $350\ ^\circ\text{C}$.

![[ce-burn-07-coal-plant-flue-gas-train.webp|560]]
*Figure 7. Integrated coal-fired power plant flue-gas treatment train following the course low-dust reference sequence (Boiler/Economizer → ESP → SCR → Air Preheater → GGH → Wet FGD → GGH reheat → ID Fan/Stack), with the modern high-dust SCR-before-ESP variant noted.*

Figure 7 tracks the gas path and temperatures in the Agulan Lecture 2.3 reference train (also cross-referenced in [[Combustion and Flue Gas Analysis]], Section 11):[^1]
1. **Economizer exit ($\sim 370\ ^\circ\text{C}$):** Flue gas leaves the boiler convective banks hot enough for catalytic $\text{NO}_x$ reduction.
2. **ESP:** Strips $> 99\%$ of fly ash before the catalyst bed (protecting the SCR honeycomb from erosion and plugging in a low-dust layout).
3. **SCR ($300$ to $400\ ^\circ\text{C}$):** Injects $\text{NH}_3$ over catalyst to cut $\text{NO}_x$ by $80\%$ to $90\%+$.
4. **Air Preheater (APH):** Recovers sensible heat to warm incoming combustion air and cools flue gas to roughly $130$ to $145\ ^\circ\text{C}$.
5. **Gas-Gas Heater (GGH, cooling side) → Wet Limestone FGD:** The GGH transfers heat from the $135\ ^\circ\text{C}$ FGD-inlet gas to the cold FGD-outlet gas. Inside the wet FGD, limestone slurry removes $> 90\%$ of $\text{SO}_2$ and cools the gas to saturation at $\sim 50\ ^\circ\text{C}$.
6. **GGH (reheating side) → ID Fan → Stack:** Reheating the wet gas back to $\sim 80$ to $90\ ^\circ\text{C}$ prevents visible white steam plumes, restores stack buoyancy, and keeps downstream ductwork and the chimney above the acid dew point.

### Philippine Clean Air Act (RA 8749 Section 19) limits

In the Philippines, stationary combustion sources are regulated under **Republic Act No. 8749, Section 19** (National Emission Standards for Source Specific Air Pollutants, NESSAP; reproduced in Capote & Mandawe, *Industrial Plant Engineering*, Chapter 8, pp. VIII-15 to VIII-18). All concentrations are reported in $\text{mg/Ncm}$ (milligrams per normal cubic meter) on a dry basis.[^2]

| Pollutant | Source Category (RA 8749, Sec. 19) | Maximum Permissible Limit | Reference Test Method |
| :--- | :--- | :--- | :--- |
| **Particulates (PM)** | Fuel-burning equipment (Urban / Industrial Area) | **$150\text{ mg/Ncm}$** | Gravimetric / Isokinetic |
| **Particulates (PM)** | Fuel-burning equipment (Other Areas) | **$200\text{ mg/Ncm}$** | Gravimetric / Isokinetic |
| **Sulfur Oxides ($\text{SO}_x$ as $\text{SO}_2$)** | Fuel-burning equipment (Existing Sources) | **$1{,}500\text{ mg/Ncm}$** ($1.5\text{ g/Ncm}$) | Colorimetric-Pararosaniline |
| **Sulfur Oxides ($\text{SO}_x$ as $\text{SO}_2$)** | Fuel-burning equipment (New Sources) | **$700\text{ mg/Ncm}$** ($0.7\text{ g/Ncm}$) | Colorimetric-Pararosaniline |
| **Nitrogen Oxides ($\text{NO}_x$ as $\text{NO}_2$)** | Fuel-burning steam generators (Existing Source) | **$1{,}500\text{ mg/Ncm}$** | Phenol-disulfonic acid |
| **Nitrogen Oxides ($\text{NO}_x$ as $\text{NO}_2$)** | Fuel-burning steam generators (New, Coal-fired) | **$1{,}000\text{ mg/Ncm}$** | Phenol-disulfonic acid |
| **Nitrogen Oxides ($\text{NO}_x$ as $\text{NO}_2$)** | Fuel-burning steam generators (New, Oil-fired) | **$500\text{ mg/Ncm}$** | Phenol-disulfonic acid |
| **Carbon Monoxide (CO)** | Any industrial source | **$500\text{ mg/Ncm}$** | Orsat analysis |

> [!tip] Quick fact
> Memorize the four headline RA 8749 numbers for new power-plant steam generators in urban/industrial zones: **PM = $150\text{ mg/Ncm}$**, **$\text{SO}_2$ = $700\text{ mg/Ncm}$**, **$\text{NO}_x$ = $1{,}000\text{ mg/Ncm}$ (coal) or $500\text{ mg/Ncm}$ (oil)**, and **CO = $500\text{ mg/Ncm}$**. Existing sources carry relaxed ceilings ($1{,}500\text{ mg/Ncm}$ for both $\text{SO}_2$ and $\text{NO}_x$).

---

## 8. Self-checks

> [!question]- Check 1. Why does a simplex pressure-jet oil burner have a much narrower turndown ratio than a steam-atomizing oil burner?
> > [!success]- Answer
> > In a simplex pressure-jet burner, oil mass flow scales with $\sqrt{\Delta P}$. Cutting flow to one-third reduces oil pressure to one-ninth, which starves the nozzle of atomizing energy and produces coarse droplets and smoke. A steam-atomizing burner supplies breakup energy from high-velocity steam rather than oil pressure alone, so spray quality stays fine down to $10\%$ to $12\%$ load (8:1 to 10:1 turndown).

> [!question]- Check 2. Why is flashback physically impossible in a nozzle-mix gas burner, whereas it is a design hazard in a premix gas burner?
> > [!success]- Answer
> > A premix burner mixes fuel gas and air inside a manifold upstream of the burner ports; if port velocity drops below turbulent flame speed, the flame propagates back into that flammable mixture. A nozzle-mix burner keeps gas and air in separate passages until they meet inside the furnace quarl, so no combustible mixture exists inside the burner body.

> [!question]- Check 3. A boiler operator sees black smoke at the stack and high CO on the flue-gas analyzer, while stack temperature is unusually low. Should they increase or decrease combustion air, and what happens to dry flue-gas loss?
> > [!success]- Answer
> > Increase combustion air (check oil preheat temperature and atomizer tips as well). Black smoke and high CO mean the furnace is operating on the fuel-rich side of the loss curve (Figure 4). Adding air eliminates incomplete combustion loss rapidly; dry flue-gas sensible heat loss rises slightly, but total combustion loss drops sharply until reaching the optimum excess-air knee.

> [!question]- Check 4. Which component is NOT part of a typical pulverized-coal burner: air registers, nozzle, atomizer, or ignitor?
> > [!success]- Answer
> > **Atomizer.** Atomizers break liquid fuel oil into fine droplets. A pulverized-coal burner uses air registers (to swirl secondary air), a coal-air nozzle, and a pilot ignitor.

> [!question]- Check 5. Why does a circulating fluidized-bed (CFB) boiler inherently emit far less thermal $\text{NO}_x$ than a cyclone furnace?
> > [!success]- Answer
> > Thermal $\text{NO}_x$ rises exponentially above $1{,}500\ ^\circ\text{C}$. A CFB operates at a uniform $800$ to $900\ ^\circ\text{C}$, well below the thermal $\text{NO}_x$ threshold, whereas a wet-bottom cyclone furnace runs above $1{,}650\ ^\circ\text{C}$ to keep coal ash molten as liquid slag.

> [!question]- Check 6. What happens if an SNCR system injects ammonia into a furnace zone that is (a) too cold ($700\ ^\circ\text{C}$) or (b) too hot ($1{,}250\ ^\circ\text{C}$)?
> > [!success]- Answer
> > (a) At $700\ ^\circ\text{C}$ (below the $850$ to $1{,}100\ ^\circ\text{C}$ window), the non-catalytic reduction reaction is too slow, causing high **ammonia slip** (unreacted $\text{NH}_3$ leaving the stack or forming fouling ammonium bisulfate downstream). (b) At $1{,}250\ ^\circ\text{C}$ (above the window), ammonia oxidizes with $\text{O}_2$ to create *more* $\text{NO}$.

> [!question]- Check 7. In an ESP following the Deutsch-Anderson equation, if you double the collector plate area $A$ while keeping $Q$ and $w$ constant, does outlet dust concentration drop by half?
> > [!success]- Answer
> > No, it drops far more than half. Penetration is $P = 1 - \eta = e^{-wA/Q}$. Doubling $A$ **squares** the penetration ($P_{\text{new}} = P_{\text{old}}^2$). For example, if an ESP was at $90\%$ efficiency ($P = 0.10$), doubling plate area brings efficiency to $99\%$ ($P = 0.01$) and cuts outlet dust by a factor of $10$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Burner rating and oil preheater steam
- **Spot it:** Boiler steam rate $\dot{m}_s$, steam/feedwater enthalpies, boiler efficiency $\eta_b$, oil HHV, and either turndown ratio or oil preheat $\Delta T$.
- **3-Minute Steps:**
  1. Compute $\dot{Q}_{\text{out}} = \dot{m}_s (h_s - h_f)$ (convert $\text{kg/h} \to \text{kg/s}$ first).
  2. Divide by $\eta_b$ to get $\dot{Q}_{\text{in}}$, then divide by $\text{HHV}$ for $\dot{m}_{f,\text{max}}$.
  3. Apply $\text{TDR} = \dot{Q}_{\text{max}}/\dot{Q}_{\text{min}}$; for oil preheat, $\dot{m}_{\text{steam}} = \dot{m}_f c_p \Delta T / (\eta_{\text{pre}} h_{fg})$.
- **Traps & conventions:** Never multiply $\dot{Q}_{\text{out}}$ by $\eta_b$; fuel input is always larger than steam output. Check whether oil specific heat is given in $\text{kJ}/(\text{kg}\cdot\text{K})$ or $\text{BTU}/(\text{lb}\cdot{}^\circ\text{F})$.
- **Sanity check:** Oil preheater steam is usually $0.3\%$ to $1.0\%$ of main boiler steam output.

### Pattern 2: Stoker Heat Release Rates and Grate Efficiency
- **Spot it:** Coal rate $\dot{m}_f$, $\text{HHV}$, grate area $A_g$, furnace volume $V_f$, fuel ash fraction $a$, and refuse unburned-carbon fraction $c_r$.
- **3-Minute Steps:**
  1. Compute $\dot{Q}_f = \dot{m}_f \cdot \text{HHV}$; divide by $A_g$ for $\text{GHRR}$ and by $V_f$ for $\text{FVHRR}$.
  2. Find refuse per kg coal by ash balance: $m_{\text{refuse}} = a / (1 - c_r)$, then unburned carbon $m_c = c_r \cdot m_{\text{refuse}}$.
  3. Compute $e_{\text{grate}} = 1 - m_c Q_c / \text{HHV}$.
- **Traps & conventions:** Do **not** set $m_c = c_r \times a$ directly because $c_r$ is measured as a mass fraction of total *refuse* (ash plus carbon).
- **Sanity check:** Grate efficiency for a well-run stoker is typically $94\%$ to $98\%$.

### Pattern 3: Pulverizer Mill Sizing and Primary/Secondary Air Split
- **Spot it:** Plant MW output, overall efficiency $\eta_o$, coal HHV, mill nameplate capacity, HGI derating factor, and PA percentage.
- **3-Minute Steps:**
  1. Find $\dot{m}_f = P_{\text{net}} / (\eta_o \cdot \text{HHV})$ and convert to $\text{t/h}$ ($\times 3.6$).
  2. Multiply nameplate mill capacity by $F_{\text{HGI}}$, divide $\dot{m}_f$ by derated capacity, and **round up** to get running mills; add $1$ standby mill if requested.
  3. Multiply $\dot{m}_f$ by $(A/F)_a$ for total air, then split by PA% and SA%.
- **Traps & conventions:** Always round *up* for running mills; rounding down overloads the pulverizers.
- **Sanity check:** Typical PA-to-coal mass ratio is $1.5$ to $2.5\text{ kg PA/kg coal}$.

### Pattern 4: ESP Sizing and Outage Check (Deutsch-Anderson)
- **Spot it:** Actual gas flow $Q$ ($\text{m}^3\text{/s}$), inlet/outlet dust loadings (or RA 8749 limit), and migration velocity $w$.
- **3-Minute Steps:**
  1. Compute $\eta = 1 - C_{\text{out}}/C_{\text{in}}$.
  2. Compute $\text{SCA} = -\ln(1 - \eta)/w$ and $A = \text{SCA} \cdot Q$.
  3. For a field trip (fraction $f$ remaining), compute $\eta' = 1 - \exp(-w \cdot f \cdot \text{SCA})$ and $C_{\text{out}}' = (1 - \eta') C_{\text{in}}$.
- **Traps & conventions:** Use **actual** volumetric flow $Q$ at ESP temperature (not $\text{Ncm/s}$) in $A = \text{SCA} \cdot Q$.
- **Sanity check:** Utility coal ESPs typically need $\text{SCA} = 40$ to $100\text{ m}^2/(\text{m}^3/\text{s})$.

### Pattern 5: Wet Limestone FGD Stoichiometry and RA 8749 Compliance
- **Spot it:** Coal flow, sulfur mass fraction, flue gas per kg coal ($\text{Ncm/kg}$), FGD removal efficiency, $\text{Ca/S}$ molar ratio, and limestone purity.
- **3-Minute Steps:**
  1. Convert fuel S to $\text{SO}_2$: $\dot{m}_{\text{SO}_2,\text{in}} = f_{\text{ox}} \cdot \dot{m}_{\text{S}} \cdot (64/32)$.
  2. Divide by $\dot{V}_g$ ($\text{Ncm/s}$) and multiply by $10^6$ to get $\text{mg/Ncm}$; apply $(1 - \eta_{\text{FGD}})$ and compare against RA 8749 ($700$ new / $1{,}500$ existing).
  3. Find $\dot{n}_{\text{SO}_2,\text{rem}} = \eta_{\text{FGD}} \dot{m}_{\text{SO}_2,\text{in}} / 64$; multiply by $(\text{Ca/S})(100)/\text{purity}$ for raw limestone and by $172$ for dry gypsum.
- **Traps & conventions:** Check whether $\text{Ca/S}$ is defined per mole of $\text{SO}_2$ *removed* or *entering* (state your basis clearly). Do not confuse anhydrous $\text{CaSO}_4$ ($136$) with dihydrate gypsum $\text{CaSO}_4\cdot 2\text{H}_2\text{O}$ ($172$).
- **Sanity check:** Gypsum mass produced is roughly $1.5\times$ the mass of raw limestone consumed ($172/100 \approx 1.72$ before purity and $\text{Ca/S}$).

---

## Appendix A. Formula sheet

| Quantity | Formula | Typical Units |
| :--- | :--- | :--- |
| Burner thermal input | $\dot{Q}_{\text{in}} = \dot{m}_f \cdot \text{HHV} = \dot{Q}_{\text{out}} / \eta_b$ | $\text{kW}$ or $\text{MW}$ |
| Turndown ratio | $\text{TDR} = \dot{Q}_{\text{max}} / \dot{Q}_{\text{min}} = \dot{m}_{f,\text{max}} / \dot{m}_{f,\text{min}}$ | dimensionless (e.g., 4:1) |
| Fuel oil preheater steam | $\dot{m}_{\text{steam}} = \dot{m}_f c_p (T_2 - T_1) / (\eta_{\text{pre}} h_{fg})$ | $\text{kg/s}$ |
| Subsonic gas orifice flow | $\dot{m}_g = C_d A_{\text{orif}} \sqrt{2 \rho_{\text{up}} \Delta P}$ | $\text{kg/s}$ |
| Wobbe Index | $W_I = \text{HHV}_v / \sqrt{\text{SG}}$ | $\text{MJ/m}^3$ |
| Grate heat release rate | $\text{GHRR} = (\dot{m}_f \cdot \text{HHV}) / A_g$ | $\text{kW/m}^2$ |
| Furnace volumetric heat release | $\text{FVHRR} = (\dot{m}_f \cdot \text{HHV}) / V_f$ | $\text{kW/m}^3$ |
| Unburned carbon in refuse | $m_c = c_r \cdot \dfrac{a}{1 - c_r}$ | $\text{kg C/kg coal}$ |
| Grate efficiency | $e_{\text{grate}} = 1 - \dfrac{m_c Q_c}{\text{HHV}}$ | dimensionless (%) |
| Boiler & furnace efficiency | $e_{bf} = \dfrac{\dot{m}_s (h_s - h_f)}{\dot{m}_f \text{HHV} - \dot{m}_{\text{ash}} Q_{\text{ash}}}$ | dimensionless (%) |
| ESP Deutsch-Anderson | $\eta = 1 - \exp\!\left(-\dfrac{w A}{Q}\right) = 1 - \exp(-w \cdot \text{SCA})$ | dimensionless (%) |
| ESP Specific Collection Area | $\text{SCA} = A / Q = -\ln(1 - \eta) / w$ | $\text{m}^2/(\text{m}^3/\text{s})$ |
| FGD raw limestone rate | $\dot{m}_{\text{ls}} = \dot{n}_{\text{SO}_2,\text{rem}} (\text{Ca/S}) \dfrac{100}{\text{purity}}$ | $\text{kg/s}$ |
| FGD dry gypsum rate | $\dot{m}_{\text{gyp}} = \dot{n}_{\text{SO}_2,\text{rem}} (172)$ | $\text{kg/s}$ |

---

## Appendix B. Board traps

1. **Coal burner vs. oil burner parts:** An atomizer belongs to an oil burner, never a pulverized-coal burner (ALCO Element 209).
2. **Rotary-cup maintenance classification:** Cleaning the spinning cup on a rotary-cup oil burner is **preventive maintenance** (ALCO Element 205).
3. **Major fuel-oil pollutant:** Sulfur dioxide ($\text{SO}_2$) is the textbook board answer for the major air pollutant from burning fuel oils (ALCO Element 218).
4. **Flue-gas $\text{CO}_2$ benchmark:** Efficiently fired industrial boilers run near **$12\%$ $\text{CO}_2$** by dry volume (ALCO Element 200).
5. **Boiler efficiency vs. grate efficiency:** Overall heat transfer from fuel to water/steam is **boiler efficiency**, whereas grate efficiency only accounts for unburned carbon in ash (Labra p. 46; ALCO Element 217).
6. **Ash-balance mistake on grate loss:** Refuse mass is $a / (1 - c_r)$, not $a$; using $c_r \cdot a$ underestimates unburned carbon loss.
7. **ESP flow rate basis:** Deutsch-Anderson uses **actual** volumetric flow $Q$ at ESP temperature, while RA 8749 limits use **normal** cubic meters ($\text{Ncm}$). Mixing the two skews plate area by $30\%$ to $40\%$.
8. **SCR vs. SNCR temperature swap:** SCR is the *lower*-temperature catalytic process ($300$ to $400\ ^\circ\text{C}$, $80\%$ to $90\%+$ removal); SNCR is the *higher*-temperature non-catalytic process ($850$ to $1{,}100\ ^\circ\text{C}$, $30\%$ to $60\%$ removal).
9. **Gypsum molar mass:** Wet FGD gypsum is calcium sulfate *dihydrate* ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$, $M = 172$) rather than anhydrous $\text{CaSO}_4$ ($136$).
10. **Bunker C preheat window:** Grade 6 oil needs preheating to $100$ to $130\ ^\circ\text{C}$ for atomization, while Grades 1, 2, and 4 generally do not require preheating (Labra p. 22).
11. **RA 8749 existing vs. new source limits:** New-source $\text{SO}_2$ is $700\text{ mg/Ncm}$ (less than half the $1{,}500\text{ mg/Ncm}$ existing limit); new-source $\text{NO}_x$ splits into $1{,}000\text{ mg/Ncm}$ (coal) and $500\text{ mg/Ncm}$ (oil).
12. **Cross-limiting order during load swings:** Increase **air before fuel** when ramping up; cut **fuel before air** when ramping down.

---

## Appendix C. Source index

### References used

| Source | Coverage in this pack |
| :--- | :--- |
| Labra, *Power Plant Engineering* (pp. 21 to 22, 45 to 46) | Pulverized-coal firing arrangements (vertical, impact, horizontal, tangential), fuel oil grades 1 to 6, wood/biomass firing, grate/furnace/boiler efficiency definitions |
| Capote & Mandawe, *Industrial Plant Engineering* (Ch. 8, pp. VIII-15 to VIII-18; p. 481) | RA 8749 Section 19 stationary emission limits and test methods; particulate separator classes (gravitational, inertial, ESP) |
| ALCO Review Center, *PIPE Book* (pp. 192 to 195) | Past ME Board Exam Elements 200, 205, 209, 217, and 218 (Apr 1998) |
| Agulan, *Lecture 2.3* (Slides 12 to 13) | Coal-plant flue-gas treatment train sequence (ESP → SCR → APH → GGH → Wet FGD → GGH → Stack) and wet FGD chemistry |
| Republic Act No. 8749 (Section 19, NESSAP) | Philippine statutory emission limits for PM, $\text{SO}_x$, $\text{NO}_x$, and CO |
| [[Combustion and Flue Gas Analysis]] | Prerequisite stoichiometry, excess air, heavy-oil preheating, pulverizer sizing, CFB limestone capture, and SCR/SNCR ranges |

### Figures

| Figure | File | Concept shown |
| :--- | :--- | :--- |
| Figure 1 | `ce-burn-01-industrial-burner-anatomy.webp` | Dual-fuel industrial burner cross-section and recirculation stabilization zone |
| Figure 2 | `ce-burn-02-oil-viscosity-atomization.webp` | Oil viscosity vs. temperature curves, Bunker C preheat window, and 3 atomizer types |
| Figure 3 | `ce-burn-03-stoker-and-pc-firing.webp` | Mechanical stoker bed, direct-fired pulverized coal loop, and tangential firing plan view |
| Figure 4 | `ce-burn-04-excess-air-loss-curve.webp` | Incomplete vs. dry flue-gas loss curves and fuel excess-air operating bands |
| Figure 5 | `ce-burn-05-nox-temperature-windows.webp` | Thermal $\text{NO}_x$ surge above $1{,}500\ ^\circ\text{C}$ and SCR vs. SNCR temperature windows |
| Figure 6 | `ce-burn-06-particulate-and-fgd-systems.webp` | Particulate collector grade-efficiency curves and wet limestone FGD absorber tower |
| Figure 7 | `ce-burn-07-coal-plant-flue-gas-train.webp` | Integrated coal-plant flue-gas treatment train and high-dust vs. low-dust SCR note |

[^1]: **High-dust vs. low-dust SCR placement.** Agulan Lecture 2.3 shows a **low-dust** layout (hot-side ESP ahead of SCR so fly ash does not erode or plug the catalyst). Many modern utility coal plants instead use a **high-dust** layout (Economizer → SCR → Air Preheater → cold-side ESP → Wet FGD), placing a wide-pitch SCR catalyst directly at the economizer outlet ($350\ ^\circ\text{C}$) so the ESP can run reliably at cold-side temperatures ($130$ to $150\ ^\circ\text{C}$). Both layouts exist in practice; follow the course diagram when a question specifies the low-dust sequence.

[^2]: **Normal cubic meter ($\text{Ncm}$) reference temperature.** Philippine DENR-EMB regulations under RA 8749 (following US EPA standard conditions) define $\text{Ncm}$ at $25\ ^\circ\text{C}$ ($298.15\text{ K}$) and $101.325\text{ kPa}$ dry, whereas European ISO/DIN standards define $\text{Nm}^3$ at $0\ ^\circ\text{C}$ ($273.15\text{ K}$) and $101.325\text{ kPa}$ dry. Always use the reference temperature stated in the problem when converting between actual $\text{m}^3$ and $\text{Ncm}$.
