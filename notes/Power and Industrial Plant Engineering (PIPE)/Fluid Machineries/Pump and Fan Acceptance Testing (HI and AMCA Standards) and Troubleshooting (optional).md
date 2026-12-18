---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Fluid Machineries
topic: "Pumps"
subtopic:
  - "Pump acceptance testing (ANSI/HI 14.6 and ISO 9906)"
  - "Fan laboratory and field testing (AMCA 210 and AMCA 203)"
  - "Fan system effect factors (AMCA 201)"
  - "Vibration acceptance and equipment troubleshooting"
concepts:
  - "factory acceptance test"
  - "acceptance grades 1U, 1E, 1B, 2B, 2U, 3B"
  - "guarantee point cross-hair tolerance"
  - "speed correction via affinity laws"
  - "NPSH3 cavitation test"
  - "hydrostatic shell test"
  - "AMCA 210 installation types A, B, C, D"
  - "Pitot-static duct traverse"
  - "Log-Tchebycheff traverse"
  - "System Effect Factor (SEF)"
  - "effective duct length"
  - "Preferred Operating Region (POR)"
  - "ISO 10816-7 vibration zones"
  - "FFT frequency diagnostics"
sources:
  - "ANSI/HI 14.6-2016 / ISO 9906:2012, Rotodynamic Pumps: Hydraulic Performance Acceptance Tests"
  - "ANSI/HI 9.6.3, Rotodynamic Pumps: Guideline for Operating Regions"
  - "ANSI/HI 9.6.4-2022 / ISO 10816-7:2009, Rotodynamic Pumps: Vibration Measurement and Allowable Values"
  - "ANSI/AMCA 210 / ASHRAE 51, Laboratory Methods of Testing Fans for Certified Aerodynamic Performance Rating"
  - "AMCA Publication 201, Fans and Systems"
  - "AMCA Publication 203, Field Performance Measurement of Fan Systems"
  - "Karassik, Messina, Cooper, and Heald, Pump Handbook (4th ed.)"
  - "[[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation]]"
  - "[[Fans and Blowers]]"
status: unread
board-subject: PIPE
tags:
  - reading-pack
  - pipe
  - fluid-machineries
  - pumps
  - fans
  - acceptance-testing
  - troubleshooting
  - optional
needs:
  - "[[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation]]"
  - "[[Fans and Blowers]]"
---

# Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting (optional)

> [!abstract] Overview
> - **Governing standards (Section 1):** Why factory acceptance tests and field performance tests exist, and how ANSI/HI 14.6 (ISO 9906), ANSI/AMCA 210, AMCA 201, and AMCA 203 divide laboratory guarantees from installed field behavior.
> - **Pump acceptance testing (Section 2):** Closed-loop test stands, gauge datum and velocity-head corrections, affinity-law speed translation, the six ANSI/HI 14.6 acceptance grades (`1U`, `1E`, `1B`, `2B`, `2U`, `3B`), guarantee-point cross-hair evaluation, $\text{NPSH}_3$ cavitation verification, and hydrostatic shell testing.
> - **Fan laboratory and field testing (Section 3):** AMCA 210 installation types (A through D), Pitot-static duct traverses (log-linear circular and Log-Tchebycheff rectangular grids), velocity averaging, and air-density correction back to catalog standard air ($\rho_{\text{std}} = 1.20\text{ kg/m}^3$).
> - **Fan System Effect (Section 4):** How close-coupled elbows and poor inlet conditions shift the actual system curve upward through the System Effect Factor (SEF), the 100% effective duct length rule, and the power penalty of recovering lost airflow by increasing fan speed.
> - **Vibration and troubleshooting (Section 5):** Preferred Operating Region (POR, 70% to 120% BEP), ANSI/HI 9.6.4 and ISO 10816-7 vibration zones, FFT frequency signatures, and symptom-to-root-cause troubleshooting matrices for pumps and fans.

**Sources.** Drawn from authoritative engineering standards and handbooks: Hydraulic Institute ANSI/HI 14.6-2016 (harmonized with ISO 9906:2012), ANSI/HI 9.6.3, ANSI/HI 9.6.4-2022, ISO 10816-7:2009, ANSI/AMCA 210 (ANSI/ASHRAE 51), AMCA Publication 201 (*Fans and Systems*), AMCA Publication 203 (*Field Performance Measurement of Fan Systems*), and Karassik et al. (*Pump Handbook*, 4th ed.). Notation follows [[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation]] and [[Fans and Blowers]].

**How to read this pack.** Sections 1 and 2 cover hydraulic acceptance testing for rotodynamic pumps. Sections 3 and 4 cover laboratory and field testing for fans, with Pitot traverses and System Effect calculations. Section 5 links operating regions and vibration spectra to practical plant troubleshooting. Work through the five Python-verified examples with a calculator, test yourself on the six self-checks in Section 6, and use the Board-Exam Solving Guide for fast exam-style execution.

**Assumed background.** You should already be comfortable with total dynamic head (TDH), $\text{NPSH}_A$ and $\text{NPSH}_R$, pump affinity laws, and system head curves ($H_{\text{sys}} = H_{\text{static}} + K Q^2$) from [[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation]], as well as fan static, velocity, and total heads, mechanical efficiency ($e_m$), static efficiency ($e_s$), and the three fan laws from [[Fans and Blowers]].

## 1. Purpose of acceptance testing and the governing standards

A catalog performance curve is a prediction drawn from prototype testing or family scaling. Before a plant owner pays for a 150 kW boiler feed pump or an industrial induced-draft fan, someone has to verify that the actual cast, machined, and assembled unit delivers its contracted flow, head or pressure, and efficiency without cavitating or shaking its bearings apart. Acceptance testing provides the contractual and physical test protocol that verifies performance before shipment (Factory Acceptance Test, FAT) or after installation on site (Site Acceptance Test, SAT).

Testing a pump or fan inside a factory loop is fundamentally different from testing it inside a real plant. A manufacturer's test stand has long straight pipe runs, calibrated Venturi meters or airflow nozzles, precision pressure rings, and clean cold water or uniform room air. A field installation rarely offers those conditions: elbows sit right on the discharge flange, suction sumps swirl, duct velocities vary wildly across the cross-section, and air density shifts with site elevation and process temperature. Because of that gap, standards separate **laboratory rating and factory acceptance** from **field performance measurement**.

> [!info] Factory Acceptance Test (FAT) vs. Field Performance Test
> A **Factory Acceptance Test (FAT)** verifies a machine's contracted guarantee point on a calibrated manufacturer test stand under controlled fluid and piping conditions *(ANSI/HI 14.6-2016, Sec. 14.6.1)*. A **Field Performance Test** measures the combined behavior of the machine and its installed piping or ductwork on site, where inlet swirl, fittings, and fluid property shifts directly alter the operating point *(AMCA 203)*.

> [!tip] Quick fact
> ANSI/HI 14.6 (2011, 2016, 2022) and ISO 9906 (2012) are **harmonized** rotodynamic pump test standards: they share the exact same six acceptance grades (`1U`, `1E`, `1B`, `2B`, `2U`, `3B`) and identical tolerance tables. They replace the older ANSI/HI 1.6, ANSI/HI 2.6, and ISO 9906:1999 editions.

| Equipment | Laboratory / Factory Standard | Field / System Standard | Vibration & Operating Region Standard |
|---|---|---|---|
| Rotodynamic pumps (centrifugal, mixed, axial) | ANSI/HI 14.6 / ISO 9906 (Grades 1, 2, 3) | ANSI/HI 14.6 Informative Annexes / ASME PTC 8.2 | ANSI/HI 9.6.3 (POR/AOR); ANSI/HI 9.6.4 / ISO 10816-7 |
| Industrial fans and blowers | ANSI/AMCA 210 / ANSI/ASHRAE 51 | AMCA Publication 203 (Field Testing) | AMCA 201 (System Effect); AMCA 204 (Balance & Vibration) |

*Table 1. Primary Hydraulic Institute (HI), ISO, and Air Movement and Control Association (AMCA) standards governing pump and fan testing and diagnostics.*

![[pump-fan-test-01-pump-test-stand.webp|580]]
*Figure 1. Closed-loop rotodynamic pump acceptance test stand showing the air/vacuum pressurization tank for $\text{NPSH}_3$ testing, suction piezometer ring, gauge elevation datums ($z_{sg}$, $z_{dg}$), torque/speed sensor, flow meter, throttle valve, and cooling coil. Adapted from ANSI/HI 14.6 / ISO 9906 test loop principles.*

Look at Figure 1 to see why a closed-loop test stand can test every performance guarantee on one rig. Closing or opening the discharge throttle valve walks the pump across its entire $H$–$Q$ curve from near shutoff to runout. Adjusting the air pressure or vacuum at the top of the closed tank lowers $\text{NPSH}_A$ at constant flow and constant speed to measure $\text{NPSH}_3$ directly. The cooling coil removes the shaft power converted into heat so water temperature and vapor pressure $P_v$ stay constant during long runs.

## 2. Pump hydraulic acceptance testing under ANSI/HI 14.6 and ISO 9906

In a pump acceptance test, the engineer measures four primary quantities at five or more operating points bracketing the guarantee point: volumetric flow rate $Q$, suction and discharge static pressures $P_{sg}$ and $P_{dg}$, shaft speed $N$, and shaft input power $P_t$ (using a calibrated torque meter or a calibrated drive motor with known electrical efficiency) *(ANSI/HI 14.6-2016, Sec. 14.6.3)*.

### Test-stand total dynamic head and datum correction

A common mistake when reading test-stand gauges is subtracting the raw discharge and suction gauge pressures directly. Two physical corrections are almost always required. First, pressure gauges sit at elevations $z_{sg}$ and $z_{dg}$ relative to the horizontal pump centerline datum ($z = 0$). If the sensing lines are filled with the pumped liquid of specific weight $\gamma = \rho g$, the static pressure at the pump centerline is higher than the gauge reading by $\gamma z_g$ when the gauge sits above the centerline ($z_g > 0$). Second, if the discharge nozzle diameter $D_d$ is smaller than the suction nozzle diameter $D_s$, the water leaves faster than it enters, so the pump added kinetic energy equal to $(V_d^2 - V_s^2)/(2g)$.

Combining static pressure, gauge elevation, and velocity head gives the exact test-stand total dynamic head $H_t$:

$$H_t = \left(\frac{P_{dg}}{\gamma} + z_{dg}\right) - \left(\frac{P_{sg}}{\gamma} + z_{sg}\right) + \frac{V_d^2 - V_s^2}{2g}$$

where $P_{dg}$ and $P_{sg}$ are gauge pressures (with vacuum entered as negative), $z_{dg}$ and $z_{sg}$ are positive when the gauge is above the pump centerline datum, and $V = Q / (\pi D^2 / 4)$. For Grade 1 tests, ANSI/HI 14.6 requires four pressure taps spaced $90^\circ$ apart around the pipe circumference connected by a **piezometer ring manifold** to average out circumferential pressure variations; Grades 2 and 3 allow a single tap *(ANSI/HI 14.6-2016, Annex A)*.

> [!tip] Quick fact
> When a pump is tested at a speed $N_t$ different from its contractual rated speed $N_r$ (within the standard's allowable speed range, typically $\pm 20\%$ for performance tests), every measured point $(Q_t, H_t, P_t)$ must be translated to rated speed using the affinity laws before checking tolerances: $Q_r = Q_t (N_r/N_t)$, $H_r = H_t (N_r/N_t)^2$, and $P_r = P_t (N_r/N_t)^3$, with $\eta_r \approx \eta_t$ *(ISO 9906:2012, Sec. 4.4.3)*.

### Acceptance grades and the guarantee-point cross-hair rule

Because manufacturing castings have small surface and passage variations, no two production impellers produce an identical curve down to the last millimeter of head. ANSI/HI 14.6 and ISO 9906 define three accuracy levels divided into **six acceptance grades** for pumps with shaft input power above $10\text{ kW}$. The letter **U** stands for **unilateral** (zero negative tolerance on flow or head), **B** stands for **bilateral** (symmetric plus/minus tolerance on flow and head), and **E** stands for **energy-efficiency** (bilateral on flow and head, but zero negative tolerance on efficiency) *(ISO 9906:2012, Table 8; ANSI/HI 14.6-2016, Table 14.6.3.4)*.

| Acceptance grade | Flow tolerance $\tau_Q$ (mandatory) | Total head tolerance $\tau_H$ (mandatory) | Power tolerance $\tau_P$ (optional) | Efficiency tolerance $\tau_\eta$ (optional) | Typical application |
|---|---|---|---|---|---|
| **1U** | $+10\%$ (0% minus) | $+6\%$ (0% minus) | $+10\%$ | $\ge 0\%$ | Critical services forbidding any shortfall in $Q$, $H$, or $\eta$ |
| **1E** | $\pm 5\%$ | $\pm 3\%$ | $+4\%$ | $\ge 0\%$ | High-duty energy-critical pumps (power plants, large waterworks) |
| **1B** | $\pm 5\%$ | $\pm 3\%$ | $+4\%$ | $-3\%$ (relative) | Precision industrial and process pumps |
| **2B** | $\pm 8\%$ | $\pm 5\%$ | $+8\%$ | $-5\%$ (relative) | Default industrial acceptance (ASME B73.1, ISO 2858) |
| **2U** | $+16\%$ (0% minus) | $+10\%$ (0% minus) | $+16\%$ | $-5\%$ (relative) | General service forbidding negative $Q$ or $H$ shortfall |
| **3B** | $\pm 9\%$ | $\pm 7\%$ | $+9\%$ | $-7\%$ (relative) | Commercial, HVAC, and standard stock pumps |

*Table 2. ANSI/HI 14.6 / ISO 9906 hydraulic performance acceptance grades and tolerances for pumps with shaft power input $> 10\text{ kW}$ *(ISO 9906:2012, Table 8)*.*

> [!info] Guarantee-point cross-hair evaluation rule
> To evaluate hydraulic acceptance at the contractual guarantee point $(Q_G, H_G)$, draw a horizontal tolerance bar of length $\tau_Q$ through $H_G$ and a vertical tolerance bar of height $\tau_H$ through $Q_G$. The pump **passes** its flow-head guarantee if the rated-speed tested $H$–$Q$ curve intersects **either** the horizontal $\tau_Q$ bar **or** the vertical $\tau_H$ bar, or both *(ISO 9906:2012, Sec. 4.4.3)*.

Three rules in Table 2 frequently catch engineers off guard:
1. **Either power or efficiency, never both.** Because efficiency $\eta = \gamma Q H / P$ is coupled to shaft power $P$, the purchaser may contractually guarantee either maximum shaft power ($\tau_P$) or minimum efficiency ($\tau_\eta$) at the guarantee point, **not both** *(ANSI/HI 14.6-2016, Table 14.6.3.4)*.
2. **Efficiency tolerance is relative, not percentage points.** A $-3\%$ efficiency tolerance on a guaranteed efficiency of $\eta_G = 78.0\%$ means $\eta_{\min} = 0.780 \times (1 - 0.03) = 75.66\%$, **not** $78.0\% - 3.0\% = 75.0\%$.
3. **Small pumps ($\le 10\text{ kW}$).** For pumps with shaft input power at or below $10\text{ kW}$, Table 2 tolerances are often tighter than casting repeatability allows. Unless otherwise specified, ISO 9906 / ANSI/HI 14.6 defaults to $\tau_Q = \pm 10\%$ and $\tau_H = \pm 8\%$ *(ISO 9906:2012, Sec. 4.4.2)*.

![[pump-fan-test-02-hi14-6-tolerance-crosshair.webp|600]]
*Figure 2. ANSI/HI 14.6 / ISO 9906 guarantee-point cross-hair evaluation comparing (a) bilateral Grade 1B ($\pm 5\%$ flow, $\pm 3\%$ head) and (b) unilateral Grade 1U ($+10\%$ flow, $+6\%$ head, zero negative shortfall permitted).*

### $\text{NPSH}_3$ cavitation acceptance and hydrostatic shell testing

As derived in [[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation]], manufacturers define required suction head through a constant-speed, constant-flow test where suction pressure is progressively lowered until total dynamic head drops by **3%** below the non-cavitating baseline $H_0$:

$$H_3 = 0.97 \, H_0$$

$$\text{NPSH}_A = \frac{P_{\text{atm}} + P_{sg} + \gamma z_{sg} - P_v}{\gamma} + \frac{V_s^2}{2g}$$

The value of $\text{NPSH}_A$ interpolated at $H = H_3$ is the pump's $\text{NPSH}_3$. For acceptance, the measured $\text{NPSH}_3$ must be **less than or equal to** the guaranteed $\text{NPSH}_R$ (no upward exceedance is allowed on $\text{NPSH}_3$).

In addition to hydraulic testing, pressure-containing casings undergo a **hydrostatic pressure test** before shipment: the assembled casing is pressurized with clean water to **$1.5$ times the maximum allowable working pressure (MAWP)** and held for a minimum of **10 minutes** (30 minutes under API 610 for refinery pumps) with zero visible leakage or weeping through the casing walls or joints *(ANSI/HI 14.6; Karassik et al., Pump Handbook)*.

> [!example] Worked Example 1. Factory acceptance test with gauge datum correction and Grade 1B vs. 1E evaluation
> A horizontal centrifugal pump is contracted for a guarantee point of $Q_G = 0.080\text{ m}^3/\text{s}$, $H_G = 45.0\text{ m}$, and $\eta_G = 78.0\%$ at rated speed $N_r = 1780\text{ rpm}$. During the factory test with water at $20^\circ\text{C}$ ($\rho = 998.2\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$), the test motor runs at $N_t = 1750\text{ rpm}$ and delivers $Q_t = 0.0780\text{ m}^3/\text{s}$ through a $200\text{ mm}$ ID suction pipe and a $150\text{ mm}$ ID discharge pipe. Water-filled gauges read $P_{sg} = -12.0\text{ kPa}$ (vacuum) at $z_{sg} = +0.25\text{ m}$ above centerline and $P_{dg} = +415.0\text{ kPa}$ at $z_{dg} = +0.65\text{ m}$ above centerline. The torque meter measures shaft input power $P_t = 44.2\text{ kW}$. Determine the pump's rated-speed performance and evaluate acceptance under ANSI/HI 14.6 **Grade 1B** and **Grade 1E**. *(Illustrative board-format example built on ANSI/HI 14.6 / ISO 9906)*
>
> **Basis.** Clean water at $20^\circ\text{C}$; constant efficiency over the small $1.7\%$ speed translation; ANSI/HI 14.6 Table 2 tolerances for shaft power $> 10\text{ kW}$.
>
> **Step 1. Specific weight and nozzle velocities**
> $$\gamma = \frac{\rho g}{1000} = \frac{(998.2\text{ kg/m}^3)(9.81\text{ m/s}^2)}{1000} = 9.7923\text{ kN/m}^3$$
> $$A_s = \frac{\pi (0.200\text{ m})^2}{4} = 0.031416\text{ m}^2, \quad V_s = \frac{0.0780\text{ m}^3/\text{s}}{0.031416\text{ m}^2} = 2.4828\text{ m/s}, \quad \frac{V_s^2}{2g} = \frac{(2.4828)^2}{2(9.81)} = 0.3142\text{ m}$$
> $$A_d = \frac{\pi (0.150\text{ m})^2}{4} = 0.017671\text{ m}^2, \quad V_d = \frac{0.0780\text{ m}^3/\text{s}}{0.017671\text{ m}^2} = 4.4139\text{ m/s}, \quad \frac{V_d^2}{2g} = \frac{(4.4139)^2}{2(9.81)} = 0.9930\text{ m}$$
>
> **Step 2. Test-stand total dynamic head and efficiency at $N_t = 1750\text{ rpm}$**
> $$h_{s,\text{CL}} = \frac{-12.0\text{ kPa}}{9.7923\text{ kN/m}^3} + 0.25\text{ m} = -1.2254 + 0.25 = -0.9754\text{ m}$$
> $$h_{d,\text{CL}} = \frac{415.0\text{ kPa}}{9.7923\text{ kN/m}^3} + 0.65\text{ m} = 42.3801 + 0.65 = 43.0301\text{ m}$$
> $$H_t = (43.0301 - (-0.9754)) + (0.9930 - 0.3142) = 44.0055 + 0.6788 = 44.684\text{ m}$$
> $$P_{\text{hyd},t} = \gamma Q_t H_t = (9.7923\text{ kN/m}^3)(0.0780\text{ m}^3/\text{s})(44.684\text{ m}) = 34.130\text{ kW}$$
> $$\eta_t = \frac{P_{\text{hyd},t}}{P_t} = \frac{34.130\text{ kW}}{44.2\text{ kW}} = 0.7722 = 77.22\%$$
>
> **Step 3. Translate test point to rated speed $N_r = 1780\text{ rpm}$**
> $$\frac{N_r}{N_t} = \frac{1780}{1750} = 1.01714$$
> $$Q_r = (0.0780\text{ m}^3/\text{s})(1.01714) = 0.07934\text{ m}^3/\text{s} \quad (-0.83\%\text{ vs. }Q_G)$$
> $$H_r = (44.684\text{ m})(1.01714)^2 = 46.229\text{ m} \quad (+2.73\%\text{ vs. }H_G)$$
> $$P_r = (44.2\text{ kW})(1.01714)^3 = 46.51\text{ kW}, \quad \eta_r = 77.22\%$$
>
> **Step 4. Evaluate acceptance under Grade 1B and Grade 1E**
> Both Grade 1B and Grade 1E allow $\tau_Q = \pm 5\%$ and $\tau_H = \pm 3\%$. Since $Q_r$ is within $-0.83\%$ and $H_r$ is within $+2.73\%$, the tested $H$–$Q$ curve passes the cross-hair flow-head band for both grades.
> Check efficiency (relative deviation):
> $$\frac{\eta_r - \eta_G}{\eta_G} = \frac{77.22\% - 78.00\%}{78.00\%} = -1.00\%$$
> - **Grade 1B** allows $\tau_\eta = -3\%$ relative ($\eta_{\min} = 0.780 \times 0.97 = 75.66\%$): since $77.22\% \ge 75.66\%$, **PASS**.
> - **Grade 1E** requires $\tau_\eta \ge 0\%$ ($\eta_{\min} = 78.00\%$): since $77.22\% < 78.00\%$, **FAIL** on efficiency.
>
> > [!success] Answer
> > At rated speed ($1780\text{ rpm}$): $Q_r = 0.0793\text{ m}^3/\text{s}$, $H_r = 46.23\text{ m}$, $P_r = 46.51\text{ kW}$, $\eta_r = 77.22\%$. The pump **passes Grade 1B** but **fails Grade 1E** due to a $-1.00\%$ relative efficiency shortfall.

> [!example] Worked Example 2. $\text{NPSH}_3$ cavitation test interpolation and hydrostatic shell test
> The pump from Example 1 is tested for cavitation at constant flow $Q = 0.080\text{ m}^3/\text{s}$ and $N = 1780\text{ rpm}$ using water at $25^\circ\text{C}$ ($\rho = 997.0\text{ kg/m}^3$, $P_v = 3.169\text{ kPa}$, barometric pressure $P_{\text{atm}} = 100.8\text{ kPa}$). The suction pipe ID is $200\text{ mm}$ and the vacuum gauge sits at the pump centerline ($z_{sg} = 0$). The non-cavitating baseline head is $H_0 = 45.80\text{ m}$, and the contracted limit is $\text{NPSH}_R \le 3.80\text{ m}$. As tank vacuum increases, two points bracket the 3% head drop: at $P_{sg} = -62.0\text{ kPa}$, $H = 44.75\text{ m}$; at $P_{sg} = -68.0\text{ kPa}$, $H = 43.95\text{ m}$.
> 1. Interpolate $\text{NPSH}_3$ and determine whether the pump passes its cavitation guarantee.
> 2. If the casing MAWP is $1600\text{ kPa}$, what hydrostatic test pressure and minimum hold duration apply under ANSI/HI 14.6? *(Illustrative board-format example built on ANSI/HI 14.6)*
>
> **Basis.** $g = 9.81\text{ m/s}^2$; linear interpolation between the two bracketing $\text{NPSH}_A$ points.
>
> **Step 1. Specific weight, suction velocity head, and 3% head threshold**
> $$\gamma = \frac{(997.0)(9.81)}{1000} = 9.7806\text{ kN/m}^3$$
> $$V_s = \frac{0.080\text{ m}^3/\text{s}}{\pi(0.200\text{ m})^2/4} = 2.5465\text{ m/s}, \quad \frac{V_s^2}{2g} = \frac{(2.5465)^2}{2(9.81)} = 0.3305\text{ m}$$
> $$H_3 = 0.97 \, H_0 = 0.97(45.80\text{ m}) = 44.426\text{ m}$$
>
> **Step 2. Compute $\text{NPSH}_A$ at the two bracketing points**
>
> | Test point | $P_{sg}$ (kPa) | $P_{s,\text{abs}} = P_{\text{atm}} + P_{sg}$ (kPa) | $\text{NPSH}_A$ (m) | Measured $H$ (m) | Head drop (%) |
> |---|---:|---:|---:|---:|---:|
> | Point A | $-62.0$ | $38.80$ | $3.974$ | $44.75$ | $2.29\%$ |
> | **Target ($H_3$)** | N/A | N/A | **$3.725$** | **$44.426$** | **$3.00\%$** |
> | Point B | $-68.0$ | $32.80$ | $3.360$ | $43.95$ | $4.04\%$ |
>
> Point A: $\text{NPSH}_{A,1} = \dfrac{38.80 - 3.169}{9.7806} + 0.3305 = 3.6430 + 0.3305 = 3.974\text{ m}$
> Point B: $\text{NPSH}_{A,2} = \dfrac{32.80 - 3.169}{9.7806} + 0.3305 = 3.0296 + 0.3305 = 3.360\text{ m}$
>
> **Step 3. Linear interpolation for $\text{NPSH}_3$**
> $$f = \frac{44.75 - 44.426}{44.75 - 43.95} = \frac{0.324}{0.800} = 0.4050$$
> $$\text{NPSH}_3 = 3.974 - 0.4050(3.974 - 3.360) = 3.725\text{ m}$$
> Since $3.73\text{ m} \le 3.80\text{ m}$, the pump **passes** its $\text{NPSH}_R$ guarantee.
>
> **Step 4. Hydrostatic shell test**
> $$P_{\text{hydro}} = 1.5 \times \text{MAWP} = 1.5(1600\text{ kPa}) = 2400\text{ kPa} = 2.40\text{ MPa}$$
> Minimum hold time under ANSI/HI 14.6: **10 minutes** with zero visible leakage.
>
> > [!success] Answer
> > 1. $\text{NPSH}_3 = 3.73\text{ m} \le 3.80\text{ m}$ (**PASS**).
> > 2. Hydrostatic test at $2.40\text{ MPa}$ ($2400\text{ kPa}$) held for at least $10\text{ minutes}$.

## 3. Fan laboratory rating (AMCA 210) and field testing (AMCA 203)

A fan handles compressible air at low pressure rise (typically below $6.7\text{ kPa}$), where duct walls, velocity profiles, and air density change the measured performance sharply. In the laboratory, **ANSI/AMCA 210** (co-published as **ANSI/ASHRAE 51**) standardizes aerodynamic testing using calibrated multi-nozzle wind-tunnel chambers or straight Pitot-traverse ducts fitted with flow-settling screens so the air entering the flow meter is uniform and swirl-free *(ANSI/AMCA 210)*.

Because a fan behaves differently depending on whether an inlet or outlet duct guides the flow, AMCA 210 defines **four standard installation types** *(AMCA 201, Fig. 3.1; ANSI/AMCA 210)*:
- **Type A:** Free inlet, free outlet (wall exhaust fans, roof exhausters).
- **Type B:** Free inlet, ducted outlet (forced-draft blowers, supply air handlers drawing from a plenum).
- **Type C:** Ducted inlet, free outlet (exhaust fans discharging straight to atmosphere).
- **Type D:** Ducted inlet, ducted outlet (inline HVAC supply/return fans, induced-draft boiler fans).

> [!tip] Quick fact
> Never compare a field fan test against a catalog curve rated under a different AMCA 210 installation type. Adding a straight outlet duct to a free-discharge fan (moving from Type A to Type B) recovers part of the discharge velocity pressure into static pressure and shifts the fan curve upward.

![[pump-fan-test-03-amca210-types-and-traverse.webp|600]]
*Figure 3. Left: The four ANSI/AMCA 210 fan installation types (A through D). Right: Circular duct log-linear / equal-area traverse and rectangular duct Log-Tchebycheff traverse grids used in AMCA 203 field airflow testing.*

### Pitot-static duct traverse and velocity averaging (AMCA 203)

In the field, there is no calibrated nozzle chamber. Under **AMCA Publication 203**, the test engineer drills small access ports into a straight duct run (ideally at least $7.5$ equivalent diameters downstream of disturbances) and maps the velocity pressure $P_v$ across the cross-section with a Pitot-static tube connected to an inclined manometer or digital micromanometer *(AMCA 203)*.

Air velocity is fastest near the duct center and drops to zero at the duct walls inside the boundary layer. To weight the slow wall zones accurately without taking hundreds of readings, AMCA 203 prescribes two grid geometries:
1. **Circular ducts (Log-Linear or Equal-Area method):** Divide the circle into concentric rings of equal area and take readings along two perpendicular diameters (typically 12 to 20 points total).
2. **Rectangular ducts (Log-Tchebycheff method):** Place traverse points closer to the four walls than to the center (typically 25 or more points for full accuracy, minimum 16 points on smaller ducts) so wall friction is not under-counted *(AMCA 203)*.

At each grid point $i$, local velocity follows Bernoulli's relation $V_i = \sqrt{2 P_{v,i} / \rho_t}$. Because velocity varies with the **square root** of velocity pressure, you must average the **velocities** (or $\sqrt{P_{v,i}}$), **never** the raw velocity pressures:

$$\overline{V} = \frac{1}{n} \sum_{i=1}^{n} \sqrt{\frac{2 P_{v,i}}{\rho_t}} = \sqrt{\frac{2}{\rho_t}} \left( \frac{1}{n} \sum_{i=1}^{n} \sqrt{P_{v,i}} \right)$$

$$Q_t = A_{\text{internal}} \, \overline{V}, \qquad P_{v,\text{equiv}} = \frac{1}{2} \rho_t \overline{V}^2$$

By Jensen's inequality, $\sqrt{\overline{P_v}} \ge \overline{\sqrt{P_v}}$, so averaging raw $P_v$ readings first **always overstates** the true volumetric airflow. That overestimate grows larger when the velocity profile is skewed.

### Fan pressures and conversion to standard air density

Consistent with [[Fans and Blowers]], **Fan Total Pressure (FTP)** is the rise in total pressure across the fan, and **Fan Static Pressure (FSP)** equals the outlet static pressure minus the inlet total pressure:

$$\text{FTP} = P_{t2} - P_{t1} = (P_{s2} + P_{v2}) - (P_{s1} + P_{v1})$$

$$\text{FSP} = P_{s2} - P_{t1} = P_{s2} - (P_{s1} + P_{v1}) = \text{FTP} - P_{v2}$$

Notice the sign trap on a ducted inlet (Type C or Type D): the inlet static pressure $P_{s1}$ is negative (suction vacuum), so subtracting a negative $P_{s1}$ **adds** its magnitude to the fan's pressure rise, whereas the positive inlet velocity pressure $P_{v1}$ is subtracted because the air already carried that kinetic energy into the inlet.

Catalog fan curves are published at **standard air density** ($\rho_{\text{std}} = 1.20\text{ kg/m}^3$, which corresponds to $101.325\text{ kPa}$ and $21.2^\circ\text{C}$ in [[Fans and Blowers]]). To compare a field test run at speed $N_t$ and actual air density $\rho_t = P_{\text{bar}} / (R T_t)$ against the catalog curve at speed $N_c$ and $\rho_{\text{std}}$, apply the combined fan laws:

$$Q_c = Q_t \left(\frac{N_c}{N_t}\right), \qquad \Delta P_c = \Delta P_t \left(\frac{N_c}{N_t}\right)^2 \left(\frac{\rho_{\text{std}}}{\rho_t}\right), \qquad P_{\text{brake},c} = P_{\text{brake},t} \left(\frac{N_c}{N_t}\right)^3 \left(\frac{\rho_{\text{std}}}{\rho_t}\right)$$

> [!example] Worked Example 3. AMCA 203 field Pitot-static traverse, efficiency, and standard-air conversion
> An industrial Type D (ducted inlet, ducted outlet) centrifugal fan runs at $N_t = 1140\text{ rpm}$ handling hot process air at $35^\circ\text{C}$ and barometric pressure $99.6\text{ kPa}$ ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$). Both inlet and outlet ducts have internal dimensions $800\text{ mm} \times 600\text{ mm}$. A 16-point Log-Tchebycheff Pitot traverse in the discharge duct records the following velocity pressures $P_v$ (in Pa): `118, 142, 146, 122, 136, 168, 174, 140, 132, 164, 170, 138, 114, 138, 144, 120`. Mean static pressures are $P_{s1} = -185\text{ Pa}$ at the inlet and $P_{s2} = +495\text{ Pa}$ at the outlet. Measured motor electrical input is $7.85\text{ kW}$ with motor efficiency $90\%$ and V-belt drive efficiency $95\%$.
> 1. Compute actual air density $\rho_t$, average velocity $\overline{V}$, volumetric flow $Q_t$, FSP, FTP, brake power $P_{\text{brake},t}$, mechanical efficiency $e_m$, and static efficiency $e_s$.
> 2. Convert the test point to catalog conditions ($N_c = 1180\text{ rpm}$, standard air $\rho_{\text{std}} = 1.20\text{ kg/m}^3$). *(Illustrative board-format example built on AMCA 203 and [[Fans and Blowers]])*
>
> **Basis.** Ideal gas air ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$); equal inlet and outlet duct areas so $P_{v1} = P_{v2} = P_{v,\text{equiv}}$.
>
> **Step 1. Air density and internal duct area**
> $$\rho_t = \frac{P_{\text{bar}}}{R T_t} = \frac{99.6\text{ kPa}}{(0.287\text{ kJ/(kg}\cdot\text{K)})(35 + 273.15\text{ K})} = 1.1262\text{ kg/m}^3$$
> $$A = (0.800\text{ m})(0.600\text{ m}) = 0.480\text{ m}^2$$
>
> **Step 2. Average velocity from $\sqrt{P_{v,i}}$ and volumetric flow**
> Taking the square root of each of the 16 $P_v$ readings gives $\frac{1}{16}\sum \sqrt{P_{v,i}} = 11.8759\text{ Pa}^{1/2}$:
> $$\overline{V} = \sqrt{\frac{2}{1.1262\text{ kg/m}^3}} (11.8759\text{ Pa}^{1/2}) = (1.3326)(11.8759) = 15.826\text{ m/s}$$
> $$P_{v,\text{equiv}} = \frac{1}{2}(1.1262\text{ kg/m}^3)(15.826\text{ m/s})^2 = 141.04\text{ Pa}$$
> $$Q_t = A \overline{V} = (0.480\text{ m}^2)(15.826\text{ m/s}) = 7.597\text{ m}^3/\text{s} \quad (27{,}347\text{ m}^3/\text{h})$$
> *(Sanity check on the common mistake: averaging raw $P_v$ directly gives $\overline{P_v} = 141.62\text{ Pa}$ and $V = 15.859\text{ m/s}$, which overstates flow by $+0.21\%$ even in this mild profile.)*
>
> **Step 3. Fan pressures, power, and efficiencies at test conditions**
> $$\text{FSP}_t = P_{s2} - (P_{s1} + P_{v1}) = 495 - (-185 + 141.04) = 538.96\text{ Pa}$$
> $$\text{FTP}_t = (P_{s2} + P_{v2}) - (P_{s1} + P_{v1}) = P_{s2} - P_{s1} = 495 - (-185) = 680.00\text{ Pa}$$
> $$P_{\text{air},t} = \frac{Q_t \, \text{FTP}_t}{1000} = \frac{(7.5965\text{ m}^3/\text{s})(680.00\text{ Pa})}{1000} = 5.166\text{ kW}$$
> $$P_{\text{brake},t} = P_{\text{elec}} \eta_{\text{motor}} \eta_{\text{belt}} = (7.85\text{ kW})(0.90)(0.95) = 6.712\text{ kW}$$
> $$e_m = \frac{P_{\text{air},t}}{P_{\text{brake},t}} = \frac{5.166}{6.712} = 76.96\%, \qquad e_s = e_m \frac{\text{FSP}_t}{\text{FTP}_t} = (76.96\%)\left(\frac{538.96}{680.00}\right) = 61.00\%$$
>
> **Step 4. Convert to catalog speed ($1180\text{ rpm}$) and standard air ($1.20\text{ kg/m}^3$)**
> $$\frac{N_c}{N_t} = \frac{1180}{1140} = 1.03509, \qquad \frac{\rho_{\text{std}}}{\rho_t} = \frac{1.20}{1.1262} = 1.06553$$
> $$Q_c = (7.5965)(1.03509) = 7.863\text{ m}^3/\text{s}$$
> $$\text{FSP}_c = (538.96)(1.03509)^2(1.06553) = 615.3\text{ Pa}$$
> $$\text{FTP}_c = (680.00)(1.03509)^2(1.06553) = 776.3\text{ Pa}$$
> $$P_{\text{brake},c} = (6.712)(1.03509)^3(1.06553) = 7.931\text{ kW}$$
>
> > [!success] Answer
> > 1. $\rho_t = 1.126\text{ kg/m}^3$, $\overline{V} = 15.83\text{ m/s}$, $Q_t = 7.60\text{ m}^3/\text{s}$, $\text{FSP}_t = 539.0\text{ Pa}$, $\text{FTP}_t = 680.0\text{ Pa}$, $P_{\text{brake},t} = 6.71\text{ kW}$, $e_m = 77.0\%$, $e_s = 61.0\%$.
> > 2. Catalog equivalent ($1180\text{ rpm}$, $1.20\text{ kg/m}^3$): $Q_c = 7.86\text{ m}^3/\text{s}$, $\text{FSP}_c = 615.3\text{ Pa}$, $\text{FTP}_c = 776.3\text{ Pa}$, $P_{\text{brake},c} = 7.93\text{ kW}$.

## 4. Fan System Effect and System Effect Factors (AMCA 201 and AMCA 203)

When a newly commissioned fan delivers 10% to 20% less airflow than its catalog rating, the fan wheel is rarely defective. Almost always, the culprit is **System Effect** caused by ductwork connected too close to the fan inlet or outlet.

Trace the air leaving a centrifugal fan scroll. At the blast area of the outlet, the air jet is concentrated near the outer scroll wall and moves much faster than the duct average. In an AMCA 210 laboratory test, a long straight discharge duct allows that high-speed jet to expand smoothly and convert excess kinetic energy back into static pressure (static regain). If a contractor bolts a sharp $90^\circ$ elbow directly onto the fan outlet, the jet slams into the elbow wall before it can expand. Violent eddies form and that static regain is lost permanently. On the inlet side, an elbow or cramped plenum right at the fan eye creates **inlet spin**: swirl in the same direction as wheel rotation (**pre-rotation**) reduces the Euler work transferred to the air (lowering pressure and flow), while swirl opposite to rotation (**counter-rotation**) raises power draw and noise.

> [!info] System Effect Factor (SEF)
> The **System Effect Factor (SEF)** is the additional pressure loss (in Pa or in. wg) that accounts for the aerodynamic interaction between a fan and non-ideal inlet or outlet duct connections *(AMCA 201; AMCA 203)*. Like ordinary duct friction, SEF scales with the square of flow rate ($\text{SEF} \propto V^2 \propto Q^2$) and is added to the calculated system resistance curve.

### The 100% effective duct length rule

To avoid discharge System Effect completely, AMCA 201 specifies a minimum straight discharge duct length called the **100% effective duct length** ($L_{\text{eff}}$), based on the equivalent circular duct diameter $D_e = \sqrt{4 A_o / \pi}$ and the fan outlet velocity $V_o$:

- For $V_o \le 12.7\text{ m/s}$ ($2500\text{ fpm}$): $L_{\text{eff}} = 2.5 \, D_e$
- For $V_o > 12.7\text{ m/s}$: add $1.0 \, D_e$ for every additional $5.08\text{ m/s}$ ($1000\text{ fpm}$) above $12.7\text{ m/s}$ *(AMCA 201)*:

$$\frac{L_{\text{eff}}}{D_e} = 2.5 + \max\!\left(0,\; \frac{V_o - 12.7\text{ m/s}}{5.08\text{ m/s}}\right)$$

> [!tip] Quick fact
> When an installed fan shows a flow deficit in an AMCA 203 field test, **do not** compare the measured duct static pressure alone against the catalog curve. Add the estimated System Effect Factor to the measured static pressure rise: $\text{FSP}_{\text{fan}} = P_{s2} - (P_{s1} + P_{v1}) + \text{SEF}$. If that sum lands on the catalog curve, the fan is meeting its rating and the ductwork is at fault *(AMCA 203)*.

![[pump-fan-test-04-amca-system-effect-shift.webp|560]]
*Figure 4. AMCA 201 / 203 System Effect shift. Neglecting $\text{SEF}_1$ moves the operating point from design Point 1 to deficient field Point 4 along actual System Curve B. Recovering design airflow $Q_1$ without fixing the duct requires raising fan speed to Point 2 at a cubic power penalty.*

Figure 4 makes the economic cost of poor ductwork obvious. Because $\text{SEF}$ steepens the system curve from Curve A to Curve B, the fan settles at Point 4 with deficient airflow $Q_4 < Q_1$. If the plant engineer simply swaps sheaves to speed up the fan until $Q = Q_1$ (Point 2), shaft power rises with the **cube** of the speed ratio. The plant then pays for that extra electricity every operating hour. Fixing the duct transition removes $\text{SEF}$ and recovers $Q_1$ at Point 1 with far lower power.

> [!example] Worked Example 4. Fan System Effect check, flow deficit, and speed-recovery power penalty
> A centrifugal blower with outlet area $A_o = 0.50\text{ m}^2$ is selected at standard air ($\rho = 1.20\text{ kg/m}^3$) for design Point 1: $Q_1 = 8.00\text{ m}^3/\text{s}$ and calculated duct static loss $\text{FSP}_1 = 620\text{ Pa}$ at $N_1 = 960\text{ rpm}$. In the field, a $90^\circ$ elbow is bolted only $0.40\text{ m}$ downstream of the fan outlet, creating an AMCA 201 System Effect Factor of $\text{SEF}_1 = 145\text{ Pa}$ at $Q_1$. A field test at $960\text{ rpm}$ measures $Q_4 = 7.25\text{ m}^3/\text{s}$ and shaft brake power $P_4 = 7.40\text{ kW}$.
> 1. Calculate the 100% effective duct length $L_{\text{eff}}$ and confirm why System Effect occurs.
> 2. Calculate the actual total static pressure developed by the fan at Point 4 (including $\text{SEF}_4$).
> 3. Find the new fan speed $N_2$ and shaft power $P_2$ required to restore $Q_1 = 8.00\text{ m}^3/\text{s}$ without modifying the duct, and compare $P_2$ against the power $P_{\text{ideal}}$ if the elbow were relocated to eliminate SEF. *(Illustrative board-format example built on AMCA 201 / 203)*
>
> **Basis.** Parabolic system curves ($\Delta P \propto Q^2$); constant fan efficiency along the actual system curve B during speed scaling.
>
> **Step 1. Outlet velocity, equivalent diameter, and 100% effective duct length**
> $$V_o = \frac{Q_1}{A_o} = \frac{8.00\text{ m}^3/\text{s}}{0.50\text{ m}^2} = 16.00\text{ m/s}$$
> $$D_e = \sqrt{\frac{4 A_o}{\pi}} = \sqrt{\frac{4(0.50\text{ m}^2)}{\pi}} = 0.798\text{ m}$$
> $$\frac{L_{\text{eff}}}{D_e} = 2.5 + \frac{16.00 - 12.7}{5.08} = 2.5 + 0.65 = 3.15$$
> $$L_{\text{eff}} = (3.15)(0.798\text{ m}) = 2.51\text{ m}$$
> Because the installed straight duct ($0.40\text{ m}$) is far shorter than $2.51\text{ m}$, the discharge jet cannot expand; severe System Effect is present.
>
> **Step 2. Actual system pressure at design flow (Point 2) and field flow (Point 4)**
> $$\text{FSP}_2 = \text{FSP}_1 + \text{SEF}_1 = 620\text{ Pa} + 145\text{ Pa} = 765\text{ Pa}$$
> Scaling along actual System Curve B to $Q_4 = 7.25\text{ m}^3/\text{s}$ (a $-9.38\%$ flow deficit):
> $$\text{FSP}_{4,\text{duct}} = 620 \left(\frac{7.25}{8.00}\right)^2 = 509.2\text{ Pa}, \qquad \text{SEF}_4 = 145 \left(\frac{7.25}{8.00}\right)^2 = 119.1\text{ Pa}$$
> $$\text{FSP}_{4,\text{total}} = 509.2 + 119.1 = 628.3\text{ Pa}$$
>
> **Step 3. Speed increase and power penalty to recover $8.00\text{ m}^3/\text{s}$**
> $$N_2 = N_1 \left(\frac{Q_1}{Q_4}\right) = (960\text{ rpm})\left(\frac{8.00}{7.25}\right) = 1059.3\text{ rpm}$$
> $$P_2 = P_4 \left(\frac{Q_1}{Q_4}\right)^3 = (7.40\text{ kW})\left(\frac{8.00}{7.25}\right)^3 = 9.94\text{ kW} \quad (+34.4\%\text{ over }P_4)$$
> If the duct is rebuilt to eliminate SEF, the fan delivers the same $8.00\text{ m}^3/\text{s}$ against $620\text{ Pa}$ instead of $765\text{ Pa}$ (at comparable efficiency):
> $$P_{\text{ideal}} = P_2 \left(\frac{\text{FSP}_1}{\text{FSP}_2}\right) = (9.94\text{ kW})\left(\frac{620}{765}\right) = 8.06\text{ kW}$$
> Permanent power wasted by speeding up the fan instead of fixing the elbow: $9.94 - 8.06 = 1.88\text{ kW}$ ($19.0\%$ of input power).
>
> > [!success] Answer
> > 1. $L_{\text{eff}} = 2.51\text{ m}$ (installed $0.40\text{ m}$ causes severe System Effect).
> > 2. $\text{FSP}_{4,\text{total}} = 628.3\text{ Pa}$ ($509.2\text{ Pa}$ duct loss $+ 119.1\text{ Pa}$ SEF).
> > 3. Speeding up requires $N_2 = 1059\text{ rpm}$ and $P_2 = 9.94\text{ kW}$. That wastes $1.88\text{ kW}$ ($19.0\%$) compared to fixing the duct ($8.06\text{ kW}$).

## 5. Vibration acceptance and plant troubleshooting

A pump or fan that passes its hydraulic or aerodynamic curve can still fail early if it operates far from its Best Efficiency Point (BEP) or suffers mechanical unbalance, misalignment, or cavitation.

### Preferred Operating Region (POR) vs. Allowable Operating Region (AOR)

At BEP, the fluid angle matches the impeller vane angle and pressure around the volute circumference is uniform, so radial thrust on the shaft is near zero. Throttle a centrifugal pump far to the left of BEP (below roughly 50% to 60% of $Q_{\text{BEP}}$) and flow separates inside the impeller passages, creating violent internal vortices called **suction and discharge recirculation** alongside heavy unbalanced radial loads that bend the shaft and chew up mechanical seals and bearings. Push the pump far to the right of BEP (runout) and $\text{NPSH}_R$ spikes sharply while motor amps climb toward overload.

> [!info] Preferred Operating Region (POR) and Allowable Operating Region (AOR)
> Under **ANSI/HI 9.6.3**, the **Preferred Operating Region (POR)** is the flow band around BEP where service life is maximized and hydraulic vibration is lowest, typically **70% to 120% of $Q_{\text{BEP}}$** for standard centrifugal pumps. The **Allowable Operating Region (AOR)** is the wider flow band specified by the manufacturer where the pump may operate safely for limited periods without immediate damage *(ANSI/HI 9.6.3)*.

### Vibration acceptance limits (ANSI/HI 9.6.4 and ISO 10816-7)

Both **ANSI/HI 9.6.4-2022** and **ISO 10816-7:2009** (transitioning to ISO 20816-7) evaluate rotodynamic pump vibration using broadband **root-mean-square (RMS) velocity in mm/s** measured in three orthogonal directions (horizontal, vertical, axial) on the bearing housings *(ISO 10816-7:2009, Sec. 3.1; ANSI/HI 9.6.4-2022)*. For slow-speed machines running at or below $600\text{ rpm}$, peak-to-peak displacement (in $\mu\text{m}$) is required alongside velocity.

| Evaluation zone | Physical meaning (ISO 10816-7) | Typical Category II pump ($\le 200\text{ kW}$) limit (mm/s RMS) | Action required |
|---|---|---|---|
| **Zone A** | Newly commissioned machines in good condition | $\le 3.2$ | Normal acceptance baseline |
| **Zone B** | Acceptable for unrestricted long-term operation | $> 3.2$ to $5.1$ | Normal continuous service |
| **Zone C** | Unsatisfactory for long-term continuous operation | $> 5.1$ to $8.5$ | Operate briefly; schedule diagnostic & remedial work |
| **Zone D** | Severe vibration capable of causing immediate damage | $> 8.5$ | Shut down and correct root cause |

*Table 3. ISO 10816-7 vibration severity zones and representative Category II (general-duty, $\le 200\text{ kW}$) bearing-housing RMS velocity limits *(ISO 10816-7:2009; Europump summary)*.*

> [!tip] Quick fact
> Always take a **background vibration reading** with the pump shut down. Under ISO 10816-7, if standstill vibration transmitted from neighboring machinery exceeds **25%** of the running reading, isolate the background source before blaming the pump *(ISO 10816-7:2009)*.

![[pump-fan-test-05-por-vibration-zones.webp|560]]
*Figure 5. Centrifugal pump normalized head, efficiency, and bearing-housing vibration trend across ANSI/HI 9.6.3 Preferred Operating Region (POR, 70% to 120% BEP), Allowable Operating Region (AOR) margins, and low-flow recirculation / runout danger zones.*

### FFT vibration frequency signatures and plant troubleshooting matrices

Broadband RMS velocity tells you *how hard* a machine is shaking; a Fast Fourier Transform (FFT) spectrum tells you *why*. Letting $f_{1\times} = N / 60$ (Hz) be the shaft rotational frequency and $Z$ be the number of impeller vanes or fan blades:

| Dominant FFT frequency | Primary mechanical or hydraulic cause | Confirming field check |
|---|---|---|
| **$1\times$ RPM** (radial, high) | Rotor unbalance (fouled, corroded, or chipped impeller/wheel) | Amplitude rises with $N^2$; phase steady |
| **$2\times$ RPM** (strong axial + radial) | Shaft misalignment or bent shaft | Check laser/dial alignment and coupling wear |
| **Blade-Pass Frequency ($Z \times \text{RPM}$)** | Hydraulic/aerodynamic vane-to-cutwater interaction; severe off-BEP throttling or recirculation | Moves sharply when discharge valve/damper is opened toward BEP |
| **High-frequency broadband ($1$ to $10\text{ kHz}$)** | Cavitation bubble implosion (pumps) or bearing race spalling | Cavitation drops when suction pressure rises; gravel sound at suction eye |
| **Sub-synchronous ($0.4\times$ to $0.5\times$ RPM)** | Oil whirl in sleeve bearings, aerodynamic rotating stall (fans), or loose belt drive | Check bearing oil temperature; check fan operating left of peak pressure |

*Table 4. Standard FFT vibration frequency signatures used to separate mechanical faults from hydraulic and aerodynamic faults *(Karassik et al., Pump Handbook; ISO 10816-7)*.*

| Observed symptom | Centrifugal pump likely causes | Industrial fan likely causes |
|---|---|---|
| **Zero or very low flow** | Pump not primed / air-bound; wrong rotation; closed suction valve; clogged strainer; total static head exceeds shutoff head | Backward wheel rotation; closed damper; slipped or broken V-belts; severe inlet/outlet System Effect |
| **Low head or static pressure** | Worn wear rings (internal leakage); speed too low; entrained air/gas; undersized/trimmed impeller | Air density lower than catalog (high temperature or altitude); wrong rotation; duct leakage upstream of measurement |
| **Excessive motor power / trip** | Operating far right of BEP (runout); fluid specific gravity or viscosity higher than design; rubbing wear rings or over-tight packing | Forward-curved fan running at lower static pressure than design (overloading); cold dense air during startup; excessive belt tension |
| **Noise, vibration, and rapid seal/bearing wear** | Cavitation ($\text{NPSH}_A < \text{NPSH}_R$); low-flow recirculation ($Q < 50\%$ BEP); misalignment; pipe strain on casing | Aerodynamic stall/surge (left of peak pressure); dust buildup causing wheel unbalance; bearing wear; weak base isolation |

*Table 5. Condensed field troubleshooting matrix for centrifugal pumps and industrial fans *(Karassik et al., Pump Handbook; AMCA 201 / 203)*.*

> [!example] Worked Example 5. Field troubleshooting diagnosis using POR, ISO 10816-7, and FFT spectrum
> A $75\text{ kW}$ horizontal centrifugal cooling-water pump (Category II, $\le 200\text{ kW}$) runs at $N = 1785\text{ rpm}$ with a 6-vane impeller ($Z = 6$) and BEP flow $Q_{\text{BEP}} = 0.120\text{ m}^3/\text{s}$. Because the cooling load is low, operators throttled the discharge valve down to $Q = 0.048\text{ m}^3/\text{s}$. Maintenance records a bearing-housing vibration of $6.8\text{ mm/s}$ RMS (standstill background is $0.4\text{ mm/s}$). An FFT spectrum shows small peaks at $29.75\text{ Hz}$ ($1.4\text{ mm/s}$) and $59.50\text{ Hz}$ ($1.1\text{ mm/s}$), a dominant peak at $178.5\text{ Hz}$ ($4.9\text{ mm/s}$), and elevated broadband noise from $1$ to $5\text{ kHz}$. Diagnose the primary fault and recommend the corrective action. *(Illustrative board-format example built on ANSI/HI 9.6.3 and ISO 10816-7)*
>
> **Basis.** ANSI/HI 9.6.3 POR limits ($70\%$ to $120\%$ BEP); ISO 10816-7 Category II ($\le 200\text{ kW}$) Zone limits.
>
> **Step 1. Check background vibration and ISO 10816-7 severity zone**
> Background ratio: $0.4 / 6.8 = 5.9\% < 25\%$, so the vibration is generated by the pump itself.
> Overall reading $6.8\text{ mm/s}$ RMS lies between $5.1$ and $8.5\text{ mm/s}$ RMS, placing the pump in **Zone C** (unsatisfactory for long-term continuous operation).
>
> **Step 2. Check operating point against Preferred Operating Region (POR)**
> $$\text{POR} = 0.70 \, Q_{\text{BEP}} \text{ to } 1.20 \, Q_{\text{BEP}} = 0.084 \text{ to } 0.144\text{ m}^3/\text{s}$$
> $$\frac{Q}{Q_{\text{BEP}}} = \frac{0.048\text{ m}^3/\text{s}}{0.120\text{ m}^3/\text{s}} = 40.0\%$$
> The pump is operating far below its POR in the deep low-flow recirculation zone.
>
> **Step 3. Match FFT frequencies to shaft speed and vane count**
> $$f_{1\times} = \frac{1785\text{ rpm}}{60\text{ s/min}} = 29.75\text{ Hz} \quad (1.4\text{ mm/s, low: not primarily unbalance})$$
> $$f_{2\times} = 2(29.75\text{ Hz}) = 59.50\text{ Hz} \quad (1.1\text{ mm/s, low: not primarily misalignment})$$
> $$f_{\text{BPF}} = Z \cdot f_{1\times} = 6(29.75\text{ Hz}) = 178.5\text{ Hz} \quad (4.9\text{ mm/s, dominant peak})$$
>
> **Step 4. Root-cause diagnosis and corrective action**
> The dominant $178.5\text{ Hz}$ Blade-Pass Frequency peak paired with elevated $1$ to $5\text{ kHz}$ broadband noise at $40\%$ BEP confirms **hydraulic low-flow recirculation and severe vane-cutwater pressure pulsation**, not mechanical unbalance or misalignment. Immediate corrective action: open a minimum-flow recirculation bypass line to keep pump flow inside the POR ($\ge 0.084\text{ m}^3/\text{s}$), or install a VFD / trim the impeller to match the lower plant load (see [[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation]]).
>
> > [!success] Answer
> > **Zone C** severity ($6.8\text{ mm/s}$ RMS) driven by **low-flow hydraulic recirculation** at $40\%$ BEP (dominant $6\times$ BPF peak at $178.5\text{ Hz}$ plus broadband cavitation/recirculation noise). Fix by restoring flow into the POR ($0.084$ to $0.144\text{ m}^3/\text{s}$) via VFD speed reduction, bypass recirculation, or impeller trim.

## 6. Self-checks

> [!question]- 1. Why does ANSI/HI 14.6 forbid specifying both a maximum power tolerance ($\tau_P$) and a minimum efficiency tolerance ($\tau_\eta$) on the same guarantee point?
> > [!success]- Answer
> > Efficiency is a calculated ratio ($\eta = \gamma Q H / P$) directly coupled to $Q$, $H$, and $P$. Guaranteeing both power and efficiency simultaneously creates over-constrained, mathematically inconsistent acceptance boundaries once $Q$ and $H$ tolerances are applied.

> [!question]- 2. A pump contracted under Grade 1B has a guaranteed efficiency of $80.0\%$. During testing, its rated-speed efficiency at the guarantee point is $77.8\%$. Does it pass efficiency?
> > [!success]- Answer
> > Yes. Grade 1B efficiency tolerance is $-3\%$ **relative**, so $\eta_{\min} = 80.0\% \times (1 - 0.03) = 77.60\%$. Since $77.8\% \ge 77.60\%$, it passes. (Under Grade 1E or 1U, where $\tau_\eta \ge 0\%$, it would fail.)

> [!question]- 3. Why does averaging raw Pitot velocity pressure readings ($\overline{P_v}$) instead of averaging velocities ($\overline{\sqrt{P_v}}$) introduce a systematic error in AMCA 203 fan testing?
> > [!success]- Answer
> > Because $V \propto \sqrt{P_v}$ is a concave function, $\sqrt{\overline{P_v}} > \overline{\sqrt{P_v}}$ whenever velocity varies across the duct. Averaging $P_v$ directly always **overestimates** the true volumetric airflow.

> [!question]- 4. A centrifugal fan draws air at $5^\circ\text{C}$ during winter startup instead of its $40^\circ\text{C}$ design hot-gas condition. Why can the motor trip on overload even if the damper setting and RPM have not changed?
> > [!success]- Answer
> > A fan moves a constant volume flow $Q$ at fixed speed and damper position, while pressure and shaft brake power scale linearly with gas density ($\rho \propto 1/T$). Colder air is denser ($313.15 / 278.15 = 1.126$, a $+12.6\%$ density jump). Brake power therefore rises by $12.6\%$ and can trip motor overloads.

> [!question]- 5. Why does a $90^\circ$ elbow bolted directly onto a centrifugal fan discharge cause a System Effect loss even if the elbow's own textbook minor-loss $K$-factor was already included in the duct calculation?
> > [!success]- Answer
> > Textbook elbow loss coefficients assume a fully developed, uniform velocity profile entering the elbow. Right at the fan outlet, the blast jet is strongly nonuniform and needs at least the 100% effective duct length ($L_{\text{eff}} \ge 2.5 D_e$) to diffuse and convert velocity pressure into static pressure; placing an elbow inside that zone destroys static regain and adds extra turbulence beyond the textbook fitting loss.

> [!question]- 6. During a pump vibration check, the bearing housing reads $5.6\text{ mm/s}$ RMS while running and $2.1\text{ mm/s}$ RMS with the pump shut off. Should you condemn the pump bearings immediately?
> > [!success]- Answer
> > No. The standstill background vibration is $2.1 / 5.6 = 37.5\%$ of the running value. That exceeds the ISO 10816-7 $25\%$ threshold. Vibration is being transmitted through the slab or piping from neighboring equipment and must be isolated before evaluating the pump itself.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Pump test-stand TDH and HI 14.6 grade check
- **Spot it:** Given suction/discharge gauge readings with elevation offsets ($z_{sg}, z_{dg}$), pipe IDs ($D_s, D_d$), test speed $N_t$, rated speed $N_r$, and a guarantee grade (`1B`, `1E`, `1U`, `2B`).
- **3-Minute Steps:**
  1. Compute $\gamma = \rho g / 1000$, $V_s = Q_t/A_s$, $V_d = Q_t/A_d$.
  2. Correct both gauges to pump centerline: $h_{\text{CL}} = P_g/\gamma + z_g$ (vacuum is negative; gauge above CL is $+z_g$).
  3. Find $H_t = (h_{d,\text{CL}} - h_{s,\text{CL}}) + (V_d^2 - V_s^2)/(2g)$ and $\eta_t = \gamma Q_t H_t / P_t$.
  4. Scale to rated speed: $Q_r = Q_t(N_r/N_t)$, $H_r = H_t(N_r/N_t)^2$, $P_r = P_t(N_r/N_t)^3$.
  5. Compare % deviations against Table 2 (remember $\tau_\eta$ is relative instead of percentage points).
- **Traps & conventions:** Forgetting $(V_d^2 - V_s^2)/(2g)$ when $D_d < D_s$; subtracting $z_g$ instead of adding for a water-filled gauge line above CL; treating $-3\%$ efficiency tolerance as subtracting $3$ percentage points.
- **Sanity check:** If $N_r > N_t$, $Q_r, H_r, P_r$ must all increase, and $H_r$ increases roughly twice as fast (in %) as $Q_r$.

### Pattern 2: $\text{NPSH}_3$ cavitation test interpolation
- **Spot it:** Given non-cavitating baseline head $H_0$, constant $Q$, and two or more suction vacuum readings bracketing a 3% head drop.
- **3-Minute Steps:**
  1. Compute $H_3 = 0.97 \, H_0$ and $V_s^2/(2g)$.
  2. For each bracketing point, compute $\text{NPSH}_A = (P_{\text{atm}} + P_{sg} + \gamma z_{sg} - P_v)/\gamma + V_s^2/(2g)$.
  3. Linearly interpolate $\text{NPSH}_A$ at $H = H_3$; pass requires $\text{NPSH}_3 \le \text{NPSH}_{R,\text{guaranteed}}$.
- **Traps & conventions:** Dropping $V_s^2/(2g)$ from the suction-flange equation; entering vacuum as positive instead of negative; forgetting to convert $P_v$ to the test water temperature.
- **Sanity check:** $\text{NPSH}_3$ must lie strictly between the two bracketing $\text{NPSH}_A$ values.

### Pattern 3: AMCA 203 Pitot traverse and standard-air fan conversion
- **Spot it:** Given a table of Pitot $P_v$ readings, duct dimensions, site $P_{\text{bar}}$ and $T_a$, inlet/outlet static pressures, and catalog speed/density.
- **3-Minute Steps:**
  1. Find site density $\rho_t = P_{\text{bar}}/(0.287 \, T_K)$.
  2. Average $\sqrt{P_{v,i}}$ first, then compute $\overline{V} = \sqrt{2/\rho_t} \cdot \overline{\sqrt{P_v}}$ and $Q_t = A \overline{V}$.
  3. Compute $\text{FSP}_t = P_{s2} - (P_{s1} + P_{v1})$ and $\text{FTP}_t = (P_{s2} + P_{v2}) - (P_{s1} + P_{v1})$.
  4. Convert to catalog basis: multiply $Q$ by $(N_c/N_t)$, pressures by $(N_c/N_t)^2(\rho_{\text{std}}/\rho_t)$, and power by $(N_c/N_t)^3(\rho_{\text{std}}/\rho_t)$.
- **Traps & conventions:** Averaging raw $P_v$ directly; forgetting the minus sign on negative inlet static pressure $P_{s1}$; using outside duct dimensions instead of clear internal dimensions.
- **Sanity check:** For Type D with equal inlet/outlet ducts, $\text{FTP} = P_{s2} - P_{s1}$ and $\text{FSP} = \text{FTP} - P_v < \text{FTP}$.

### Pattern 4: AMCA 201 System Effect and speed recovery
- **Spot it:** Given design $(Q_1, \text{FSP}_1)$, an outlet elbow or poor duct length, a System Effect Factor ($\text{SEF}_1$), and field flow $Q_4$.
- **3-Minute Steps:**
  1. Check $D_e = \sqrt{4A_o/\pi}$ and $L_{\text{eff}}/D_e = 2.5 + \max(0, (V_o - 12.7)/5.08)$.
  2. Add $\text{SEF}_1$ to $\text{FSP}_1$ at design flow: $\text{FSP}_2 = \text{FSP}_1 + \text{SEF}_1$.
  3. Recover design flow along actual curve B: $N_2 = N_1(Q_1/Q_4)$ and $P_2 = P_4(Q_1/Q_4)^3$.
  4. Compare against duct-fix power $P_{\text{ideal}} = P_2(\text{FSP}_1/\text{FSP}_2)$.
- **Traps & conventions:** Subtracting SEF instead of adding it to the system curve; scaling power linearly with flow instead of with $(Q_1/Q_4)^3$.
- **Sanity check:** A 10% speed increase to recover a 10% flow deficit costs roughly 33% more shaft power ($1.1^3 = 1.331$).

### Pattern 5: Vibration and FFT fault isolation
- **Spot it:** Given pump RPM, vane count $Z$, BEP flow, operating flow, overall RMS velocity (mm/s), and FFT peak frequencies.
- **3-Minute Steps:**
  1. Check standstill background ($< 25\%$ of running) and classify RMS velocity into ISO 10816-7 Zones A to D.
  2. Compute $Q / Q_{\text{BEP}}$ and check against POR ($70\%$ to $120\%$).
  3. Compute $f_{1\times} = N/60$, $f_{2\times} = 2 f_{1\times}$, and $f_{\text{BPF}} = Z f_{1\times}$; match the dominant FFT peak to Table 4.
- **Traps & conventions:** Confusing RPM with Hz (forgetting to divide by 60); blaming unbalance when the dominant peak is at $Z \times \text{RPM}$ (hydraulic/aerodynamic).
- **Sanity check:** For a 4-pole 60 Hz motor ($\approx 1780\text{ rpm}$), $1\times \approx 29.7\text{ Hz}$, $2\times \approx 59.3\text{ Hz}$, and a 6-vane BPF sits near $178\text{ Hz}$.

## Appendix A. Formula sheet

| Quantity | Formula | Key units & notes |
|---|---|---|
| Test-stand pump TDH | $H_t = \left(\dfrac{P_{dg}}{\gamma} + z_{dg}\right) - \left(\dfrac{P_{sg}}{\gamma} + z_{sg}\right) + \dfrac{V_d^2 - V_s^2}{2g}$ | m; $z_g > 0$ above CL; vacuum $P_{sg} < 0$ |
| Pump affinity speed translation | $Q_r = Q_t\dfrac{N_r}{N_t}, \quad H_r = H_t\left(\dfrac{N_r}{N_t}\right)^2, \quad P_r = P_t\left(\dfrac{N_r}{N_t}\right)^3$ | Rated speed $N_r$ vs. test speed $N_t$ |
| Relative efficiency tolerance | $\eta_{\min} = \eta_G (1 + \tau_\eta)$ | $\tau_\eta = -0.03$ for 1B, $0$ for 1U/1E |
| $\text{NPSH}_3$ threshold | $H_3 = 0.97 \, H_0$ | $3\%$ head drop at constant $Q, N$ |
| Hydrostatic shell test | $P_{\text{hydro}} = 1.5 \times \text{MAWP}$ | Hold $\ge 10\text{ min}$ (ANSI/HI 14.6) |
| Pitot traverse average velocity | $\overline{V} = \sqrt{\dfrac{2}{\rho_t}} \left(\dfrac{1}{n}\sum_{i=1}^{n} \sqrt{P_{v,i}}\right)$ | m/s; average $\sqrt{P_v}$, never raw $P_v$ |
| Fan static & total pressure | $\text{FSP} = P_{s2} - (P_{s1} + P_{v1}), \quad \text{FTP} = (P_{s2} + P_{v2}) - (P_{s1} + P_{v1})$ | Pa; $P_{s1} < 0$ on suction side |
| Fan standard-air conversion | $Q_c = Q_t\dfrac{N_c}{N_t}, \quad \Delta P_c = \Delta P_t\left(\dfrac{N_c}{N_t}\right)^2\dfrac{\rho_{\text{std}}}{\rho_t}, \quad P_c = P_t\left(\dfrac{N_c}{N_t}\right)^3\dfrac{\rho_{\text{std}}}{\rho_t}$ | $\rho_{\text{std}} = 1.20\text{ kg/m}^3$ |
| 100% effective duct length | $\dfrac{L_{\text{eff}}}{D_e} = 2.5 + \max\!\left(0,\; \dfrac{V_o - 12.7}{5.08}\right), \quad D_e = \sqrt{\dfrac{4 A_o}{\pi}}$ | $V_o$ in m/s; $L_{\text{eff}}, D_e$ in m |
| Field fan FSP with System Effect | $\text{FSP}_{\text{fan}} = P_{s2} - (P_{s1} + P_{v1}) + \text{SEF}$ | Pa; compare sum against catalog curve |
| Pump Preferred Operating Region | $\text{POR} = 0.70 \, Q_{\text{BEP}} \text{ to } 1.20 \, Q_{\text{BEP}}$ | ANSI/HI 9.6.3 guideline |
| Shaft & blade-pass frequencies | $f_{1\times} = \dfrac{N}{60}, \quad f_{\text{BPF}} = Z \cdot f_{1\times}$ | Hz; $N$ in rpm, $Z$ = vane/blade count |

## Appendix B. Board traps

1. **Treating HI 14.6 efficiency tolerance as percentage points instead of relative percent.** A $-3\%$ tolerance on $\eta_G = 80\%$ gives $77.6\%$, not $77.0\%$.
2. **Specifying both $\tau_P$ and $\tau_\eta$ on a pump guarantee.** ANSI/HI 14.6 / ISO 9906 permits guaranteeing either maximum shaft power or minimum efficiency, never both.
3. **Forgetting the unilateral zero-minus rule on Grades 1U and 2U.** Any curve passing below $(Q_G, H_G)$ fails Grade 1U or 2U even if it sits within $0.5\%$ of the guarantee point.
4. **Requiring the pump curve to hit both tolerance bars simultaneously.** Under ISO 9906 / HI 14.6, intersecting **either** the horizontal $\tau_Q$ bar **or** the vertical $\tau_H$ bar passes the flow-head guarantee.
5. **Omitting gauge elevation correction $z_g$ or reversing its sign.** For a water-filled gauge line mounted above the pump centerline, the centerline pressure is **higher** than the gauge reading ($+\gamma z_g$).
6. **Dropping $(V_d^2 - V_s^2)/(2g)$ on a pump with a smaller discharge nozzle.** Commercial centrifugal pumps almost always have $D_d < D_s$, so $V_d > V_s$ adds measurable velocity head (often $0.5$ to $2.0\text{ m}$).
7. **Averaging Pitot velocity pressure $P_v$ directly instead of $\sqrt{P_v}$.** Because $V \propto \sqrt{P_v}$, an arithmetic average of raw $P_v$ always overstates airflow.
8. **Mixing up Fan Static Pressure (FSP) and Fan Total Pressure (FTP) on Type D fans.** When inlet and outlet ducts have equal area, $\text{FTP} = P_{s2} - P_{s1}$, while $\text{FSP} = P_{s2} - P_{s1} - P_{v1}$.
9. **Forgetting to adjust fan pressure and power for site air density.** Standard air ($\rho_{\text{std}} = 1.20\text{ kg/m}^3$) applies only near sea level at $21.2^\circ\text{C}$; hot gas lowers density and pressure, while cold startup air raises density and can overload the motor.
10. **Comparing field fan static pressure without adding System Effect Factor (SEF).** Poor inlet/outlet ductwork adds an extra SEF loss that makes a healthy fan appear to underperform its catalog curve.
11. **Confusing forward-curved and backward-curved fan overload behavior.** Removing system resistance (e.g., opening an access door) drops static pressure and increases flow, which **overloads** a forward-curved fan motor, whereas a backward-curved wheel is non-overloading.
12. **Diagnosing pump vibration without checking standstill background or BEP ratio.** Standstill vibration $> 25\%$ of running invalidates the reading; dominant $Z \times \text{RPM}$ vibration at $< 60\%$ BEP is hydraulic recirculation instead of rotor unbalance.

## Appendix C. Source index and figure specifications

### Authoritative references

| Reference | Scope used in this pack | Sections |
|---|---|---|
| ANSI/HI 14.6-2016 / ISO 9906:2012 | Harmonized rotodynamic pump acceptance grades (`1U`, `1E`, `1B`, `2B`, `2U`, `3B`), cross-hair rule, small-pump ($\le 10\text{ kW}$) rule, speed translation, $\text{NPSH}_3$, piezometer rings, hydrostatic test | Sections 1, 2; Examples 1, 2 |
| ANSI/AMCA 210 / ANSI/ASHRAE 51 | Laboratory fan test chambers, nozzle flow measurement, and installation types A, B, C, D | Sections 1, 3 |
| AMCA Publication 201 (*Fans and Systems*) | System Effect physics, System Effect Factor (SEF), 100% effective duct length rule, curve shift | Sections 3, 4; Example 4 |
| AMCA Publication 203 (*Field Performance Measurement of Fan Systems*) | Field test categories, Pitot-static traverses (log-linear circular, Log-Tchebycheff rectangular), density correction, SEF reconciliation | Sections 1, 3, 4; Examples 3, 4 |
| ANSI/HI 9.6.3 | Preferred Operating Region (POR, 70%–120% BEP) and Allowable Operating Region (AOR) | Section 5; Example 5 |
| ANSI/HI 9.6.4-2022 / ISO 10816-7:2009 | Rotodynamic pump bearing-housing RMS vibration velocity, Zones A–D, $< 600\text{ rpm}$ displacement rule, 25% background check | Section 5; Example 5 |
| Karassik et al., *Pump Handbook* (4th ed.) | Hydrostatic testing, FFT diagnostic signatures, centrifugal pump troubleshooting matrix | Sections 2, 5 |
| [[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation]] | Coherent suction-head notation ($z_s$, $\gamma$, $\text{NPSH}_A$, $\text{NPSH}_3$), system head curve notation | Sections 1, 2, 5 |
| [[Fans and Blowers]] | Coherent fan head, efficiency ($e_m, e_s$), standard air ($\rho_{\text{std}} = 1.20\text{ kg/m}^3$), and fan-law notation | Sections 1, 3, 4 |

### Figure index (all saved as `.webp` in `Images/`)

| File | Section | Content / engineering basis |
|---|---|---|
| `pump-fan-test-01-pump-test-stand.webp` | Section 1 | Closed-loop pump acceptance test stand with air/vacuum tank, piezometer ring, gauge datums, torque sensor, flow meter, throttle valve, and cooling coil |
| `pump-fan-test-02-hi14-6-tolerance-crosshair.webp` | Section 2 | ANSI/HI 14.6 / ISO 9906 bilateral Grade 1B vs. unilateral Grade 1U guarantee-point cross-hair tolerance plots |
| `pump-fan-test-03-amca210-types-and-traverse.webp` | Section 3 | AMCA 210 installation types (A–D) alongside circular log-linear / equal-area and rectangular Log-Tchebycheff Pitot traverse grids |
| `pump-fan-test-04-amca-system-effect-shift.webp` | Section 4 | AMCA 201 / 203 fan curve vs. calculated (Curve A) and actual (Curve B) system curves illustrating SEF deficit and speed-recovery power penalty |
| `pump-fan-test-05-por-vibration-zones.webp` | Section 5 | Centrifugal pump normalized head, efficiency, and bearing-housing RMS vibration trend across POR (70%–120% BEP), AOR, and danger zones with Example 5 operating point |
