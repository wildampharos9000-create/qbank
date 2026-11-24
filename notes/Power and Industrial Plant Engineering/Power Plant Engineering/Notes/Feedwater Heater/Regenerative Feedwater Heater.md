---
type: element
area: Power Plant Engineering
topic: Steam Power Plant
subtopic:
  - Feedwater heater
  - Regenerative Rankine cycle
  - Extraction steam
  - Open and closed FWH
status: solid
board-subject: PIPE
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
---

![[Pasted image 20260819152108.png]]A **regenerative feedwater heater (FWH)** is a specialized heat exchanger used in modern steam power plants running on a **Regenerative Rankine Cycle**. Its primary function is to **preheat the liquid water (feedwater)** returning from the condenser before it re-enters the main steam boiler/generator. It achieves this by using hot steam **extracted ("bled")** from intermediate stages of the steam turbine, where the steam has already performed part of its expansion work. ^2f2424
### 1. Purpose: Why Use Regenerative Feedwater Heating?

In a basic Rankine cycle, cold condensate leaves the condenser at low temperatures and is pumped straight into the boiler. The boiler then has to spend a significant amount of fuel just raising subcooled water to its boiling/saturation temperature before vaporization can even begin.

![[Condensate#^a9bd4a]]

- **Increases Plant Efficiency:** By preheating the water using internal plant steam rather than burning extra fuel in the furnace, the **average temperature at which heat is added** in the boiler is raised. According to the principles of the Carnot cycle, raising the average heat-addition temperature directly increases the overall thermal efficiency of the plant.
- **Reduces Fuel Consumption:** Because the feedwater enters the boiler already hot, less fuel needs to be burned to convert it into high-pressure superheated steam.
- **Minimizes Thermal Stress:** Feeding cold water directly into a high-temperature boiler drum creates large temperature gradients, causing severe mechanical and thermal shock on steel components. Preheating eliminates this risk.
### 2. Main Types of Regenerative Feedwater Heaters

Feedwater heaters are broadly categorized into two mechanical designs depending on how the extracted steam interacts with the feedwater:
#### A. Open Feedwater Heaters (OFWH) / Direct-Contact Heaters

- **Working Principle:** Extracted turbine steam and cold condensate flow into the same vessel and **mix directly**.
- **Pressure Requirement:** Both streams entering an OFWH must be brought to the exact same intermediate pressure.
- **Properties:**
    - Highly efficient heat transfer because fluid streams mix directly.
    - Exits as a saturated liquid at the heater's operating pressure.
    - Requires a dedicated **feed pump** right after the heater to pump the mixed liquid up to the next pressure level or boiler pressure.   
- **Deaerator Application:** Modern power plants always feature at least one open heater functioning as a **deaerator**. Heating the water to boiling point inside the deaerator strips out corrosive dissolved gases (like oxygen and carbon dioxide) before the water goes into the boiler.

![[Deaerator#^519752]]
#### B. Closed Feedwater Heaters (CFWH) / Shell-and-Tube Heaters

- **Working Principle:** Extracted steam and feedwater **do not mix directly**. High-pressure feedwater flows inside metallic tubes, while extracted steam circulates in the surrounding shell.
- **Pressure Requirement:** The tube side (feedwater) operates at full boiler operating pressure, while the shell side operates at the lower extraction pressure.
- **Handling Condensed Steam (Drains):** The extracted steam condenses on the outside of the tubes into liquid drain water, which can be handled in two ways:  
    1. **Drains Cascaded Backward:** The condensed drain water is throttled down through a trap to a lower-pressure heater or condenser.
    2. **Drains Pumped Forward:** A dedicated drain pump boosts the condensed steam directly back into the main high-pressure feedwater line.
### 3. How It Works in the Cycle Flow

1. Main superheated steam from the boiler enters the turbine at high pressure ($100\% \text{ mass flow}$).
2. After expanding through several turbine stages and doing mechanical work, a fraction ($y$) of the steam is **bled off** at an intermediate extraction port.
3. The remaining fraction ($(1-y)$) continues expanding through the turbine to the condenser.
4. The bled steam is routed to the regenerative feedwater heater where it transfers its latent and sensible heat to the returning cold condensate.
5. The preheated feedwater is then fed into the boiler requiring considerably less total heat input ($q_A$) from external fuel.