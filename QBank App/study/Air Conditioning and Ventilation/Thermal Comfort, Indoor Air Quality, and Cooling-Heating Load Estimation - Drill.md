---
type: drill-set
generated: drill_to_md
drill: acv-thermal-comfort-indoor-air-quality
area: Power and Industrial Plant Engineering (PIPE)
subject: Air Conditioning and Ventilation
semester: 4th Year - 1st Semester
topic: "Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation"
companion: "[[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation - Reviewer]]"
tags:
  - drill
---
# Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation - Reviewer]].

## Formulas from memory

> [!question]- TCF1. Metabolic unit ($1\text{ met}$) and clothing insulation unit ($1\text{ clo}$) conversions in SI and IP
> $$1\text{ met} = 58.2\text{ W/m}^2 = 18.4\text{ Btu/(h}\cdot\text{ft}^2\text{)}$$ (about $105\text{ W}$ for a $1.8\text{ m}^2$ adult) and $$1\text{ clo} = 0.155\text{ m}^2\cdot\text{K/W} = 0.880\ {}^\circ\text{F}\cdot\text{ft}^2\cdot\text{h/Btu}$$.

> [!question]- TCF2. Fanger's Predicted Percentage of Dissatisfied (PPD) equation from PMV and the ASHRAE 55 acceptable comfort bounds
> $$\text{PPD} = 100 - 95\exp\left(-0.03353\,\text{PMV}^4 - 0.2179\,\text{PMV}^2\right)$$ Acceptable comfort zone: $-0.5 \le \text{PMV} \le +0.5$ ($\text{PPD} \le 10\%$), with a $5\%$ dissatisfaction floor at $\text{PMV} = 0$ and $W \le 0.012\text{ kg/kg}$.

> [!question]- TCF3. ASHRAE Standard 62.1 breathing-zone outdoor airflow ($V_{bz}$) and zone outdoor airflow ($V_{oz}$)
> $$V_{bz} = R_p P_z + R_a A_z \qquad V_{oz} = \frac{V_{bz}}{E_z}$$ where $R_p$ is outdoor air per person, $P_z$ is zone population, $R_a$ is outdoor air per unit floor area, $A_z$ is net occupiable area, and $E_z$ is zone air distribution effectiveness.

> [!question]- TCF4. Steady-state indoor $\text{CO}_2$ mass balance ($C_s$) and volume-percent to ppm conversion
> $$C_s = C_o + \frac{N \times 10^6}{V_o}$$ with $C_s, C_o$ in ppm and $N, V_o$ in consistent flow units (e.g., L/s, with $N_p \approx 0.0052\text{ L/s}$ per sedentary adult). Conversion: $1\%\text{ by volume} = 10{,}000\text{ ppm}$.

> [!question]- TCF5. Industrial dilution ventilation rate ($Q_{\text{dil}}$) using TLV and the additive mixture rule
> $$Q_{\text{dil}} = \frac{K \cdot G_{\text{vap}} \times 10^6}{\text{TLV}}$$ where $K$ is the mixing safety factor ($3$ to $10$) and $G_{\text{vap}}$ is the vapor volumetric generation rate. For additive contaminants: $\sum (C_i / \text{TLV}_i) \le 1.0$.

> [!question]- TCF6. Sol-air temperature ($t_e$) for sunlit exterior surfaces
> $$t_e = t_o + \frac{\alpha I_t}{h_o} - \frac{\varepsilon \Delta R}{h_o}$$ where $\varepsilon \Delta R / h_o = 0\ ^\circ\text{C}$ for vertical walls and about $3.9\ ^\circ\text{C}$ ($7\ ^\circ\text{F}$) for horizontal roofs facing the open sky.

> [!question]- TCF7. Opaque wall/roof cooling load using corrected CLTD in SI ($^\circ\text{C}$) and IP ($^\circ\text{F}$)
> $$Q_{\text{opaque}} = U A \cdot \text{CLTD}_{\text{corr}}$$ with $$\text{CLTD}_{\text{corr}} = \text{CLTD}_{\text{table}} + (25.5 - t_i) + (t_{om} - 29.4)\quad(\text{SI, }^\circ\text{C})$$ (replace $25.5, 29.4$ with $78, 85$ for IP $^\circ\text{F}$), where $t_{om} = t_o - \text{DR}/2$.

> [!question]- TCF8. Total fenestration cooling load ($Q_{\text{glass}}$) and relation between SHGC and Shading Coefficient (SC)
> $$Q_{\text{glass}} = A(\text{SHGF} \cdot \text{SC} \cdot \text{CLF}) + U A(t_o - t_i)$$ with $\text{SHGC} \approx 0.87\,\text{SC}$ and $\tau + \rho + \alpha = 1$.

> [!question]- TCF9. Fluorescent lighting sensible heat gain and electric motor efficiency-upgrade heat-gain reduction inside a conditioned space
> $$Q_{\text{lights}} = W_{\text{lamp}} F_{ul} F_{sa} \text{CLF}$$ ($F_{sa} = 1.20$ to $1.25$ for magnetic fluorescent ballasts) and $$\Delta Q_m = P_{\text{shaft}}\left(\frac{1}{\eta_1} - \frac{1}{\eta_2}\right)$$ when motor and driven load stay inside the space.

> [!question]- TCF10. Outdoor air or infiltration sensible ($Q_s$) and latent ($Q_L$) cooling load equations in SI and IP
> SI: $$Q_s = 1.21\,\dot{V}_{\text{m}^3/\text{s}}\Delta t = 0.0204\,\text{cmm}\,\Delta t\text{ kW}, \qquad Q_L = 3000\,\dot{V}_{\text{m}^3/\text{s}}\Delta W = 50\,\text{cmm}\,\Delta W\text{ kW}$$ IP: $Q_s = 1.08\,\text{cfm}\,\Delta t$ and $Q_L = 4840\,\text{cfm}\,\Delta W$ in Btu/h ($\Delta W$ in lb/lb).

> [!question]- TCF11. Effective Room Loads (ERSH, ERLH), ESHF, and dehumidified supply airflow ($\text{cmm}_d$)
> $$\text{ERSH} = \text{RSH} + (\text{OASH})(\text{BF}), \qquad \text{ERLH} = \text{RLH} + (\text{OALH})(\text{BF}), \qquad \text{ESHF} = \frac{\text{ERSH}}{\text{ERSH} + \text{ERLH}}$$ $$\text{cmm}_d = \frac{\text{ERSH}_{\text{W}}}{20.4\,(t_i - t_{\text{ADP}})(1 - \text{BF})} = \frac{\text{RSH}_{\text{W}}}{20.4\,(t_i - t_s)}$$

> [!question]- TCF12. Winter peak heating load with slab-on-grade edge loss, Modified Degree-Day seasonal fuel energy, and EER/COP/SEER bridge
> $$Q_{\text{heat}} = \sum U A(t_i - t_o) + F_2 P(t_i - t_o) + \dot{m}_{\text{inf}} c_p(t_i - t_o)$$ $$E_{\text{fuel}} = \frac{Q_d}{\Delta t_d} \cdot \frac{24 \cdot \text{HDD} \cdot C_D}{\eta_f}$$ Efficiency bridge: $\text{EER} = 3.412\,\text{COP}$, $\text{kW/TR} = 12/\text{EER}$, and $P_{\text{W}} = Q_{\text{Btu/h}}/\text{SEER}$.


## Problems with fresh numbers

### TCP1

(a) An office worker wears clothing rated at 0.55 clo and works at 1.8 met (standard adult skin area $A_D = 1.8\text{ m}^2$, $1\text{ clo} = 0.155\text{ m}^2\cdot\text{K/W}$, $1\text{ met} = 58.2\text{ W/m}^2$). (b) A classroom holds 50 students (total heat 115 W/person), 18 fluorescent tubes rated at 36 W each with magnetic ballasts ($F_{sa} = 1.25$), and an envelope heat gain of 3.25 kW.

> [!question]- Part 1. Find the clothing thermal resistance $R_{cl}$ in $\text{m}^2\cdot\text{K/W}$ and the total metabolic heat rate $M$ in W.
> **Hint**
>
> $R_{cl} = 0.155\,I_{cl}$ and $M = (\text{met})(58.2)(A_D)$.
>
> **Work**
>
> $R_{cl} = (0.55)(0.155) = 0.0853\text{ m}^2\cdot\text{K/W}$; $M = (1.8)(58.2)(1.8) = 188.6\text{ W}$.
>
> **Answer:** $R_cl = 0.08525$ m^2*K/W; $M = 188.6$ W

> [!question]- Part 2. Find the total classroom cooling load $Q_{\text{total}}$ in kW.
> **Hint**
>
> Sum occupant heat, lamp wattage times ballast factor, and envelope gain in kW.
>
> **Work**
>
> $Q_{\text{occ}} = (50)(115)/1000 = 5.75\text{ kW}$, $Q_{\text{lights}} = (18)(36)(1.25)/1000 = 0.81\text{ kW}$, $Q_{\text{total}} = 5.75 + 0.81 + 3.25 = 9.81\text{ kW}$.
>
> **Answer:** $Q_total = 9.810$ kW

### TCP2

A single-zone AC unit serves a 2800 $\text{ft}^2$ (260.13 $\text{m}^2$) meeting space designed for 150 occupants ($E_z = 1.0$). ASHRAE 62.1 specifies $R_p = 7.5\text{ cfm/person}$ and $R_a = 0.12\text{ cfm/ft}^2$. Each seated occupant generates $N_p = 0.0052\text{ L/s}$ of $\text{CO}_2$, and outdoor air is at 400 ppm ($1\text{ cfm} = 0.47195\text{ L/s}$).

> [!question]- Part 1. Determine the required breathing-zone outdoor airflow $V_{bz}$ in cfm and in L/s.
> **Hint**
>
> $V_{bz} = R_p P_z + R_a A_z$, then multiply cfm by $0.47195$ to get L/s.
>
> **Work**
>
> $V_{bz} = (7.5)(150) + (0.12)(2800) = 1,461.0\text{ cfm} = (1,461.0)(0.47195) = 689.5\text{ L/s}$.
>
> **Answer:** $V_bz (cfm) = 1,461.0$ cfm; $V_bz (L/s) = 689.5$ L/s

> [!question]- Part 2. Find the steady-state indoor $\text{CO}_2$ concentration $C_s$ in ppm.
> **Hint**
>
> $C_s = C_o + (P_z N_p \times 10^6)/V_{bz,\text{L/s}}$.
>
> **Work**
>
> $N = (150)(0.0052) = 0.780\text{ L/s}$; $C_s = 400 + (0.780 \times 10^6)/(689.5) = 1,531\text{ ppm}$.
>
> **Answer:** $C_s = 1,531$ ppm

> [!question]- Part 3. If the room were naturally ventilated through an exterior wall, find the minimum PSME Code openable wall area in $\text{m}^2$.
> **Hint**
>
> PSME Code requires exterior natural-ventilation openings of at least $4\%$ of net floor area.
>
> **Work**
>
> $A_{\text{ext,min}} = 0.04(260.13) = 10.41\text{ m}^2$.
>
> **Answer:** $A_ext,min = 10.41$ m^2

### TCP3

An office ($t_i = 22.0\ ^\circ\text{C}$, $t_o = 32.0\ ^\circ\text{C}$, daily range $\text{DR} = 10.5\ ^\circ\text{C}$) has a vertical west wall ($A_{\text{wall}} = 52.0\text{ m}^2$, $U_{\text{wall}} = 2.10\text{ W/(m}^2\cdot\text{K)}$, $\alpha = 0.75$, $h_o = 23.0\text{ W/(m}^2\cdot\text{K)}$) receiving $I_t = 575\text{ W/m}^2$ with base $\text{CLTD} = 18.0\ ^\circ\text{C}$. The wall also holds $15.0\text{ m}^2$ of glazing ($U_g = 4.4\text{ W/(m}^2\cdot\text{K)}$, $\text{SHGF} = 740\text{ W/m}^2$, $\text{SC} = 0.60$, $\text{CLF} = 0.82$).

> [!question]- Part 1. Find the west-wall sol-air temperature $t_e$ in $^\circ\text{C}$ (vertical wall sky correction is zero).
> **Hint**
>
> $t_e = t_o + \alpha I_t / h_o$.
>
> **Work**
>
> $t_e = 32.0 + (0.75)(575)/(23.0) = 50.75\ ^\circ\text{C}$.
>
> **Answer:** $t_e = 50.75$ degC

> [!question]- Part 2. Find the corrected $\text{CLTD}_{\text{corr}}$ in $^\circ\text{C}$ and the wall cooling load $Q_{\text{wall}}$ in kW.
> **Hint**
>
> Compute $t_{om} = t_o - \text{DR}/2$, then $\text{CLTD}_{\text{corr}} = \text{CLTD} + (25.5 - t_i) + (t_{om} - 29.4)$.
>
> **Work**
>
> $t_{om} = 32.0 - 10.5/2 = 26.75\ ^\circ\text{C}$; $\text{CLTD}_{\text{corr}} = 18.0 + (25.5 - 22.0) + (26.75 - 29.4) = 18.85\ ^\circ\text{C}$; $Q_{\text{wall}} = (2.10)(52.0)(18.85)/1000 = 2.058\text{ kW}$.
>
> **Answer:** $CLTD_corr = 18.85$ degC; $Q_wall = 2.058$ kW

> [!question]- Part 3. Find the total west-window cooling load $Q_{\text{glass}}$ (solar plus conductive) in kW.
> **Hint**
>
> $Q_{\text{glass}} = A_g(\text{SHGF}\cdot\text{SC}\cdot\text{CLF}) + U_g A_g(t_o - t_i)$.
>
> **Work**
>
> $Q_{\text{solar}} = (15.0)(740)(0.60)(0.82) = 5,461\text{ W}$; $Q_{\text{cond}} = (4.4)(15.0)(32.0 - 22.0) = 660\text{ W}$; $Q_{\text{glass}} = (5,461 + 660)/1000 = 6.121\text{ kW}$.
>
> **Answer:** $Q_glass = 6.121$ kW

### TCP4

(a) Inside a conditioned plant room, a 125 hp electric motor operating at full load with efficiency $\eta_1 = 0.900$ is replaced by a high-efficiency 125 hp motor with $\eta_2 = 0.970$ (both motor and driven machine stay inside the space; $1\text{ hp} = 0.7457\text{ kW}$). (b) A single-room building (45 ft by 50 ft by 9 ft high) has a blower-door curve $Q = C(\Delta P)^{0.65}$ with $C = 140\text{ cfm/Pa}^{0.65}$ at a driving pressure $\Delta P = 4.6\text{ Pa}$.

> [!question]- Part 1. Calculate the reduction in space sensible heat gain $\Delta Q_m$ in kW.
> **Hint**
>
> Electrical input is $P_{\text{shaft}}/\eta$, so $\Delta Q_m = P_{\text{shaft}}(1/\eta_1 - 1/\eta_2)$.
>
> **Work**
>
> $P_{\text{shaft}} = (125)(0.7457) = 93.21\text{ kW}$; $\Delta Q_m = (93.21)(1/0.900 - 1/0.970) = 7.47\text{ kW}$.
>
> **Answer:** $dQ_m = 7.474$ kW

> [!question]- Part 2. Find the infiltration rate $Q_{\text{inf}}$ in cfm and the air changes per hour (ACH) in $\text{h}^{-1}$.
> **Hint**
>
> $Q_{\text{inf}} = C(\Delta P)^{0.65}$ and $\text{ACH} = 60\,Q_{\text{inf}}/V_{\text{room}}$.
>
> **Work**
>
> $Q_{\text{inf}} = (140)(4.6)^{0.65} = 377.5\text{ cfm}$; $V_{\text{room}} = 20,250\text{ ft}^3$; $\text{ACH} = 60(377.5)/20,250 = 1.12\text{ h}^{-1}$.
>
> **Answer:** $Q_inf = 377.5$ cfm; $ACH = 1.119$ 1/h

### TCP5

An office cooling-load estimate gives $\text{RSH} = 70.0\text{ kW}$ and $\text{RLH} = 21.0\text{ kW}$ (already including safety and supply-side factors). Outdoor ventilation air is 18 cmm at $t_o = 39\ ^\circ\text{C}$ and $W_o = 0.018\text{ kg/kg}$; room design is $t_i = 24.0\ ^\circ\text{C}$ and $W_i = 0.0095\text{ kg/kg}$. The cooling coil has bypass factor $\text{BF} = 0.23$ and apparatus dew point $t_{\text{ADP}} = 11.0\ ^\circ\text{C}$. Use Arora constants ($0.0204\text{ kW/(cmm}\cdot\text{K)}$ sensible, $50\text{ kW/cmm}$ latent) and $1\text{ TR} = 3.517\text{ kW}$.

> [!question]- Part 1. Find the Effective Room Sensible Heat (ERSH) in kW and the Effective Sensible Heat Factor (ESHF).
> **Hint**
>
> Compute $\text{OASH}$ and $\text{OALH}$, add the bypassed fraction $\text{BF}$ to RSH and RLH, then take $\text{ERSH}/(\text{ERSH}+\text{ERLH})$.
>
> **Work**
>
> $\text{OASH} = 0.0204(18)(39 - 24.0) = 5.51\text{ kW}$; $\text{OALH} = 50(18)(0.018 - 0.0095) = 7.65\text{ kW}$; $\text{ERSH} = 70.0 + (5.51)(0.23) = 71.27\text{ kW}$; $\text{ERLH} = 21.0 + (7.65)(0.23) = 22.76\text{ kW}$; $\text{ESHF} = 71.27/(71.27 + 22.76) = 0.758$.
>
> **Answer:** $ERSH = 71.27$ kW; $ESHF = 0.7579$ -

> [!question]- Part 2. Find the cooling coil refrigeration capacity in TR.
> **Hint**
>
> $\text{GTH} = \text{RSH} + \text{RLH} + \text{OASH} + \text{OALH}$, then divide by $3.517\text{ kW/TR}$.
>
> **Work**
>
> $\text{GTH} = 70.0 + 21.0 + 5.51 + 7.65 = 104.16\text{ kW}$; $\text{TR} = 104.16/3.517 = 29.6\text{ TR}$.
>
> **Answer:** $Capacity = 29.62$ TR

> [!question]- Part 3. Find the required dehumidified supply airflow $\text{cmm}_d$ in $\text{m}^3/\text{min}$ (cmm).
> **Hint**
>
> $\text{cmm}_d = \text{ERSH}_{\text{W}} / [20.4(t_i - t_{\text{ADP}})(1 - \text{BF})]$.
>
> **Work**
>
> $\text{cmm}_d = (71.27 \times 1000) / [20.4(24.0 - 11.0)(1 - 0.23)] = 349.0\text{ cmm}$.
>
> **Answer:** $cmm_d = 349.0$ cmm

### TCP6

A single-story office (volume $V = 600\text{ m}^3$) is heated to $t_i = 19\ ^\circ\text{C}$ when outdoor design temperature is $t_o = 2\ ^\circ\text{C}$. Envelope data: net walls $110\text{ m}^2$ ($U = 0.60\text{ W/(m}^2\cdot\text{K)}$), windows $45\text{ m}^2$ ($U = 1.80\text{ W/(m}^2\cdot\text{K)}$), roof $170\text{ m}^2$ ($U = 0.40\text{ W/(m}^2\cdot\text{K)}$), slab-on-grade exposed perimeter $P = 52\text{ m}$ ($F_2 = 0.90\text{ W/(m}\cdot\text{K)}$), and infiltration $0.85\text{ ACH}$. Take $\rho_a = 1.20\text{ kg/m}^3$ and $c_p = 1006\text{ J/(kg}\cdot\text{K)}$ with zero solar or internal gain credit.

> [!question]- Part 1. Find the slab-on-grade floor edge heat loss $Q_{\text{slab}}$ in W.
> **Hint**
>
> $Q_{\text{slab}} = F_2 P (t_i - t_o)$.
>
> **Work**
>
> $\Delta t = 19 - (2) = 17\text{ K}$; $Q_{\text{slab}} = (0.90)(52)(17) = 795.6\text{ W}$.
>
> **Answer:** $Q_slab = 795.6$ W

> [!question]- Part 2. Find the total peak winter heating load $Q_{\text{heat}}$ in kW.
> **Hint**
>
> Sum steady wall/glass/roof transmission, slab edge loss, and infiltration sensible loss.
>
> **Work**
>
> $Q_{\text{trans}} = 3,655.0\text{ W}$; $\dot{V}_{\text{inf}} = (0.85)(600)/3600 = 0.1417\text{ m}^3/\text{s}$; $Q_{\text{inf}} = 1.20(1006)(0.1417)(17) = 2,907.3\text{ W}$; $Q_{\text{heat}} = (3,655.0 + 795.6 + 2,907.3)/1000 = 7.36\text{ kW}$.
>
> **Answer:** $Q_heat = 7.358$ kW

### TCP7

(a) A building has a design heating load of 280000 Btu/h at $\Delta t_d = 55\ ^\circ\text{F}$ in a city with $\text{HDD} = 3250\ {}^\circ\text{F}\cdot\text{days}$ per season. Take $C_D = 0.77$, furnace efficiency $\eta_f = 0.84$, and fuel oil heating value $142000\text{ Btu/gal}$. (b) A window AC unit rated at $\text{SEER} = 16\text{ Btu/Wh}$ handles a 18000 Btu/h cooling load for 11 h/day over 110 days/yr.

> [!question]- Part 1. Estimate the seasonal heating fuel oil volume $V_{\text{oil}}$ in gallons.
> **Hint**
>
> $E_{\text{fuel}} = (Q_d / \Delta t_d)(24 \cdot \text{HDD} \cdot C_D / \eta_f)$, then divide by the fuel heating value.
>
> **Work**
>
> $E_{\text{fuel}} = (280000/55)(24 \times 3250 \times 0.77 / 0.84) = 364,000,000\text{ Btu}$; $V_{\text{oil}} = 364,000,000/142000 = 2,563.4\text{ gal}$.
>
> **Answer:** $V_oil = 2,563.4$ gal

> [!question]- Part 2. Find the AC unit's annual electricity consumption $E_{\text{annual}}$ in kWh/yr.
> **Hint**
>
> $P_{\text{elec,kW}} = (Q_{\text{Btu/h}}/\text{SEER})/1000$, then multiply by annual operating hours.
>
> **Work**
>
> $P_{\text{elec}} = (18000/16)/1000 = 1.1250\text{ kW}$; $E_{\text{annual}} = (1.1250)(11)(110) = 1,361.2\text{ kWh/yr}$.
>
> **Answer:** $E_annual = 1,361.2$ kWh/yr


## Terms

> [!question]- TCT1. Comfort air conditioning
> The simultaneous control of air temperature, humidity, cleanliness (purity), and air movement (distribution) inside an enclosed space to satisfy human physiological comfort.

> [!question]- TCT2. Effective Temperature ($\text{ET}$) vs. New Effective Temperature ($\text{ET}^*$)
> $\text{ET}$ is the temperature of still, saturated ($100\%$ RH) air producing the same warmth sensation as the actual room; $\text{ET}^*$ is the dry-bulb temperature of a uniform $50\%$ RH enclosure producing the same total skin heat loss.

> [!question]- TCT3. Metabolic unit (`met`) and clothing unit (`clo`)
> One `met` ($58.2\text{ W/m}^2$) is the metabolic heat rate per skin area of a seated adult at rest; one `clo` ($0.155\text{ m}^2\cdot\text{K/W}$) is the thermal resistance of clothing equivalent to a typical business suit.

> [!question]- TCT4. Predicted Mean Vote (PMV) and Predicted Percentage of Dissatisfied (PPD)
> PMV predicts the average thermal sensation vote of a large group on a 7-point scale from $-3$ (cold) through $0$ (neutral) to $+3$ (hot); PPD predicts the percentage of people thermally dissatisfied, with a minimum floor of $5\%$ even at $\text{PMV} = 0$.

> [!question]- TCT5. Acceptable Indoor Air Quality (ASHRAE 62.1) and Sensory Index
> Acceptable IAQ is air with no known contaminants at harmful concentrations and with which $80\%$ or more of exposed occupants do not express dissatisfaction; the sensory index is a 9-point subjective scale for rating perceived air purity and odor.

> [!question]- TCT6. Space heat gain vs. space cooling load
> Space heat gain is the instantaneous rate heat enters or is released in a space; space cooling load is the rate heat must be removed from room air to hold design temperature, equal to convective gain plus delayed release of stored radiative gain.

> [!question]- TCT7. Sol-air temperature ($t_e$)
> The hypothetical outdoor air temperature that, with no radiation exchange, would drive the same heat entry into an exterior surface as the actual combination of incident solar radiation, long-wave sky radiation, and convection.

> [!question]- TCT8. Cooling Load Temperature Difference (CLTD / ETD) and Cooling Load Factor (CLF)
> CLTD (or ETD) is a tabulated equivalent temperature difference combining periodic sol-air waves, wall thermal lag, and damping into $Q = U A \cdot \text{CLTD}_{\text{corr}}$; CLF is the fraction ($0 < \text{CLF} \le 1$) of instantaneous radiative gain appearing as room cooling load at a given hour.

> [!question]- TCT9. Thermal bridge
> A localized envelope element (such as an uninsulated steel beam, concrete column, or window mullion) with much higher thermal conductivity than the surrounding insulated assembly, creating a parallel low-resistance heat path and condensation risk.

> [!question]- TCT10. Fenestration and Shading Coefficient (SC)
> Fenestration is any glazed building-envelope aperture including glass, framing, mullions, and shading devices; SC is the ratio of solar heat gain through the actual glazing/shading assembly to that through 3 mm clear single reference glass.


## Theory check

> [!question]- TCC1. Why can two rooms at the exact same $25\ ^\circ\text{C}$ dry-bulb temperature produce very different thermal comfort votes?
> Comfort depends on six variables, not dry-bulb temperature alone: four environmental (dry-bulb temperature, mean radiant temperature, relative humidity, air velocity) and two personal (metabolic rate and clothing insulation).

> [!question]- TCC2. What are the PSME Code indoor comfort targets (temperature, RH, air movement), and where should warm air be supplied in heating mode to minimize stratification?
> PSME Code targets $20$ to $24\ ^\circ\text{C}$ effective temperature (also cited $20$ to $23.3\ ^\circ\text{C}$), $50\%$ to $60\%$ RH, and $4.6$ to $7.6\text{ m/min}$ ($4570$ to $7620\text{ mm/min}$) air movement. Because warm air rises and cold air settles, supply warm air near the floor.

> [!question]- TCC3. Why is the afternoon space cooling load usually smaller than the instantaneous space heat gain, and does latent heat gain have the same lag?
> Radiative gains pass through room air and are stored in floor slabs, walls, and furniture before convecting into room air 1 to 3 hours later (causing time lag and peak damping). Latent heat gains have zero thermal-storage lag because water vapor mixes directly with room air.

> [!question]- TCC4. If a supply fan is moved from a draw-through position (downstream of the cooling coil) to a blow-through position (upstream of the coil), how do RSH and GTH change?
> Room Sensible Heat (RSH) decreases by the fan heat amount because fan heat no longer warms cold supply air after the coil. Grand Total Heat (GTH) on the cooling coil stays unchanged because the coil still removes the fan energy.

> [!question]- TCC5. Why is the Effective Sensible Heat Factor (ESHF) typically lower than the Room Sensible Heat Factor (RSHF) in tropical summer air conditioning?
> Humid tropical outdoor air carries a higher latent-to-sensible ratio than the room. When a fraction BF of outdoor air bypasses the coil untouched, it adds proportionally more latent load ($\text{OALH}\cdot\text{BF}$) than sensible load ($\text{OASH}\cdot\text{BF}$) to the effective room load, pulling ESHF below RSHF.

> [!question]- TCC6. Why must dehumidified supply airflow be sized from RSH (with $t_i - t_s$) or ERSH (with $(1-\text{BF})(t_i - t_{\text{ADP}})$) instead of from Grand Total Heat (GTH)?
> Supply air entering the room absorbs only the room load (RSH). The fraction $(1 - \text{BF})$ of outdoor ventilation air cooled directly by the coil never enters the room as a room sensible load, even though it is part of GTH.

> [!question]- TCC7. In winter heating load calculations, why does concrete slab-on-grade heat loss scale with exposed perimeter $P$ ($Q = F_2 P \Delta t$) instead of floor area $A$?
> Deep soil beneath the center of the slab warms up and forms a long, high-resistance path to cold outdoor air, so almost all heat escapes along short curved paths near the exposed foundation edge.

> [!question]- TCC8. Why are solar radiation and occupant/lighting internal heat gains omitted when calculating peak winter heating load?
> Worst-case winter heating demand occurs just before sunrise on cold, clear nights when sunlight is zero and the building is often unoccupied, so omitting credits ensures the heating plant can maintain design temperature and warm up the empty space.
