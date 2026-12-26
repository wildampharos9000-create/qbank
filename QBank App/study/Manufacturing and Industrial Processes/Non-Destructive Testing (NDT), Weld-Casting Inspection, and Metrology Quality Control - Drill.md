---
type: drill-set
generated: drill_to_md
drill: mfg-non-destructive-testing-ndt-weld
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control"
companion: "[[Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control - Reviewer]]"
tags:
  - drill
---
# Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control - Reviewer]].

## Formulas from memory

> [!question]- NDTF1. Capillary driving pressure drawing liquid penetrant into a tight surface crack (radius $r$)
> $$\Delta P = \frac{2\gamma \cos\theta}{r}$$ where $\gamma$ is surface tension ($\text{N/m}$), $\theta$ is contact angle ($\theta < 90^\circ$ for wetting), and $r$ is effective crack radius ($\text{m}$).

> [!question]- NDTF2. Eddy Current Testing (ET) standard depth of penetration (skin depth $\delta$)
> $$\delta = \frac{1}{\sqrt{\pi f \mu_0 \mu_r \sigma}} \approx \frac{503}{\sqrt{f \mu_r \sigma}}\text{ (in mm)}$$ where $f$ is frequency ($\text{Hz}$), $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $\mu_r$ is relative permeability, and $\sigma$ is electrical conductivity ($\text{S/m}$).

> [!question]- NDTF3. Radiographic Beer-Lambert exponential attenuation law and Half-Value Layer (HVL)
> $$I = I_0 e^{-\mu x} = I_0 \left(\frac{1}{2}\right)^{x / \text{HVL}}, \qquad \text{HVL} = \frac{\ln 2}{\mu} \approx \frac{0.693}{\mu}$$ where $\mu$ is the linear attenuation coefficient ($\text{mm}^{-1}$) and $x$ is absorber thickness ($\text{mm}$).

> [!question]- NDTF4. Radiographic geometric unsharpness $U_g$ and ASME Section V limit for thickness under 50 mm
> $$U_g = \frac{F \cdot t}{d_0}, \qquad d_0 = \text{SFD} - t$$ where $F$ is focal spot size, $t$ is object-to-film distance, and $d_0$ is source-to-object distance. ASME Sec. V Art. 2 requires $U_g \le 0.51\text{ mm}$ ($0.020\text{ in.}$) for $t < 50\text{ mm}$.

> [!question]- NDTF5. Inverse-square law for radiation protection dose rate and distance
> $$I_1 d_1^2 = I_2 d_2^2 \implies d_2 = d_1 \sqrt{\frac{I_1}{I_2}}$$ where $I_1, I_2$ are dose rates ($\text{mSv/h}$) at distances $d_1, d_2$ ($\text{m}$) from a point source.

> [!question]- NDTF6. Ultrasonic specific acoustic impedance $Z$ and normal-incidence intensity reflection ($R$) and transmission ($T$)
> $$Z = \rho c, \qquad R = \left(\frac{Z_2 - Z_1}{Z_2 + Z_1}\right)^2, \qquad T = 1 - R$$ where $\rho$ is density ($\text{kg/m}^3$), $c$ is sound velocity ($\text{m/s}$), and $Z$ is in $\text{Rayl}$ ($\text{kg}/(\text{m}^2\cdot\text{s})$).

> [!question]- NDTF7. Ultrasonic straight-beam pulse-echo reflector depth $d$ from round-trip transit time $t$
> $$d = \frac{c \cdot t}{2}$$ where $c$ is longitudinal wave speed ($c_L \approx 5900\text{ m/s}$ in carbon steel) and $t$ is the round-trip time of flight ($\text{s}$).

> [!question]- NDTF8. Ultrasonic Snell's law and angle-beam half-skip ($S_{1/2}$), full-skip ($S$), and 1st-leg sound path ($P_1$)
> $$\frac{\sin\theta_1}{c_1} = \frac{\sin\theta_2}{c_2}, \qquad S_{1/2} = T \tan\theta, \qquad S = 2 T \tan\theta, \qquad P_1 = \frac{T}{\cos\theta}$$ for plate thickness $T$ and refracted shear-wave angle $\theta$.

> [!question]- NDTF9. Angle-beam ultrasonic surface distance $x$ and flaw depth $d$ on the 1st leg versus 2nd leg
> $$x = P \sin\theta$$ On the 1st leg ($P \le T/\cos\theta$): $d = P \cos\theta$. On the 2nd leg ($T/\cos\theta < P \le 2T/\cos\theta$): $d = 2T - P \cos\theta$.

> [!question]- NDTF10. The 10:1 Gagemaker's Rule (Rule of Ten) for metrology instrument resolution
> $$\text{Instrument resolution} \le \frac{\text{Tolerance}}{10} = \frac{\text{USL} - \text{LSL}}{10}$$ in the same length units as the drawing tolerance.

> [!question]- NDTF11. Gage R&R combined variation ($\sigma_{\text{gage}}$), total variation ($\sigma_{\text{total}}$), $\%\text{Tolerance}$, $\%\text{StudyVar}$, and $\text{ndc}$
> $$\sigma_{\text{gage}} = \sqrt{\sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2}, \quad \sigma_{\text{total}} = \sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{gage}}^2}, \quad \%\text{Tol} = \frac{6\sigma_{\text{gage}} }{\text{USL}-\text{LSL}}\times 100\%, \quad \%\text{SV} = \frac{\sigma_{\text{gage}} }{\sigma_{\text{total}} }\times 100\%, \quad \text{ndc} = \left\lfloor 1.41\frac{\sigma_{\text{part}} }{\sigma_{\text{gage}} } \right\rfloor$$

> [!question]- NDTF12. Acceptance sampling binomial probability of acceptance $P_a(p)$, producer's risk $\alpha$, consumer's risk $\beta$, and rectifying $\text{AOQ}$
> $$P_a(p) = \sum_{d=0}^{c} \binom{n}{d} p^d (1-p)^{n-d}, \qquad \alpha = 1 - P_a(\text{AQL}), \qquad \beta = P_a(\text{LTPD}), \qquad \text{AOQ} \approx P_a(p) \cdot p$$


## Problems with fresh numbers

### NDTP1

An inspector runs Eddy Current Testing (ET) at $f = 5\text{ kHz}$ on a non-ferromagnetic aluminum alloy plate ($\sigma = 35.0 \times 10^6\text{ S/m}$, $\mu_r = 1.0$, $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$).

> [!question]- Part 1. Find the standard depth of penetration $\delta$ in $\text{mm}$.
> **Hint**
>
> $\delta = 1/\sqrt{\pi f \mu_0 \mu_r \sigma}$ (convert $\text{m}$ to $\text{mm}$).
>
> **Work**
>
> $\delta = \frac{1000}{\sqrt{\pi (5000) (4\pi \times 10^{-7}) (1.0) (35.0 \times 10^6)}} = 1.20\text{ mm}$
>
> **Answer:** $delta = 1.203$ mm

> [!question]- Part 2. What excitation frequency in $\text{kHz}$ is required to obtain a skin depth of $\delta = 2.5\text{ mm}$ in the same plate?
> **Hint**
>
> Invert the skin-depth formula: $f = 1/(\pi \mu_0 \mu_r \sigma \delta^2)$.
>
> **Work**
>
> $f = \frac{1}{\pi (4\pi \times 10^{-7}) (1.0) (35.0 \times 10^6) (2.5 \times 10^{-3})^2} = 1.16\text{ kHz}$
>
> **Answer:** $f = 1.158$ kHz

### NDTP2

A field crew radiographs a $t = 26.0\text{ mm}$ thick carbon-steel butt weld using a gamma-ray source ($\text{HVL}_{\text{steel}} = 10.0\text{ mm}$, focal spot $F = 2.5\text{ mm}$) placed at a source-to-film distance $\text{SFD} = 850\text{ mm}$ with the film tight against the back wall. The unshielded dose rate at $d_1 = 1.0\text{ m}$ is $I_1 = 80\text{ mSv/h}$.

> [!question]- Part 1. Find the linear attenuation coefficient $\mu$ (in $\text{mm}^{-1}$) and the percentage of incident radiation transmitted through the weld.
> **Hint**
>
> $\mu = \ln 2 / \text{HVL}$ and $(I/I_0)\times 100\% = 100\,e^{-\mu t}$.
>
> **Work**
>
> $\mu = \frac{\ln 2}{ 10.0 } = 0.0693\text{ mm}^{-1}$; $\frac{I}{I_0} = e^{-(0.0693)(26.0)} = 16.49\%$
>
> **Answer:** $mu = 0.06931$ mm^-1; $I/I0 = 16.49$ %

> [!question]- Part 2. Find the geometric unsharpness $U_g$ in $\text{mm}$.
> **Hint**
>
> Use $d_0 = \text{SFD} - t$, then $U_g = F \cdot t / d_0$.
>
> **Work**
>
> $d_0 = 850 - 26.0 = 824.0\text{ mm}$; $U_g = \frac{(2.5)(26.0)}{ 824.0 } = 0.079\text{ mm}$
>
> **Answer:** $Ug = 0.07888$ mm

> [!question]- Part 3. Find the minimum unshielded barricade radius $d_2$ (in $\text{m}$) to keep the boundary dose rate at $I_2 = 0.025\text{ mSv/h}$.
> **Hint**
>
> Inverse-square law: $d_2 = d_1 \sqrt{I_1 / I_2}$.
>
> **Work**
>
> $d_2 = (1.0)\sqrt{\frac{ 80 }{ 0.025 }} = 56.6\text{ m}$
>
> **Answer:** $d2 = 56.57$ m

### NDTP3

A straight-beam ultrasonic pulse-echo probe inspects a metal plate ($\rho = 7850\text{ kg/m}^3$, longitudinal wave speed $c_L = 6100\text{ m/s}$) using a liquid couplant with acoustic impedance $Z_2 = 1.60\text{ MRayl}$. A flaw echo arrives at round-trip time $t_{\text{flaw}} = 7.5\,\mu\text{s}$ and the back-wall echo arrives at $t_{\text{bw}} = 18.0\,\mu\text{s}$.

> [!question]- Part 1. Find the metal acoustic impedance $Z_1$ (in $\text{MRayl}$) and the normal-incidence acoustic intensity transmission $T$ (in $\%$) across the metal-couplant interface.
> **Hint**
>
> $Z_1 = \rho c_L / 10^6$, $R = ((Z_2 - Z_1)/(Z_2 + Z_1))^2$, and $T = (1 - R)\times 100\%$.
>
> **Work**
>
> $Z_1 = (7850)(6100)/10^6 = 47.88\text{ MRayl}$; $T = \left[1 - \left(\frac{ 1.60 - 47.88 }{ 1.60 + 47.88 }\right)^2\right]\times 100\% = 12.52\%$
>
> **Answer:** $Z1 = 47.88$ MRayl; $T = 12.52$ %

> [!question]- Part 2. Find the flaw depth $d_{\text{flaw}}$ and total plate thickness $T_{\text{plate}}$ in $\text{mm}$.
> **Hint**
>
> Divide by 2 for the round-trip pulse-echo travel: $d = c_L t / 2$.
>
> **Work**
>
> $d_{\text{flaw}} = \frac{(6100)(7.5 \times 10^{-6})}{2} \times 1000 = 22.88\text{ mm}$; $T_{\text{plate}} = \frac{(6100)(18.0 \times 10^{-6})}{2} \times 1000 = 54.90\text{ mm}$
>
> **Answer:** $d_flaw = 22.88$ mm; $T_plate = 54.90$ mm

### NDTP4

A $45^\circ$ shear-wave angle-beam ultrasonic probe inspects a $T = 30.0\text{ mm}$ thick carbon-steel butt weld. An internal flaw indication appears at a measured sound path of $P = 67.9\text{ mm}$.

> [!question]- Part 1. Find the half-skip distance $S_{1/2}$ and full-skip distance $S_{\text{full}}$ in $\text{mm}$.
> **Hint**
>
> $S_{1/2} = T \tan\theta$ and $S_{\text{full}} = 2 T \tan\theta$.
>
> **Work**
>
> $S_{1/2} = (30.0)\tan 45^\circ = 30.00\text{ mm}$; $S_{\text{full}} = 2(30.00) = 60.00\text{ mm}$
>
> **Answer:** $S_1/2 = 30.00$ mm; $S_full = 60.00$ mm

> [!question]- Part 2. Find the horizontal surface distance $x$ from the probe index point and the flaw depth $d$ below the top surface in $\text{mm}$.
> **Hint**
>
> Check $P_1 = T/\cos\theta$. Since $P_1 < P < 2P_1$, the flaw is on the 2nd leg: $x = P \sin\theta$ and $d = 2T - P \cos\theta$.
>
> **Work**
>
> $P_1 = 30.0/\cos 45^\circ = 42.43\text{ mm} < 67.9\text{ mm}$ (2nd leg); $x = (67.9)\sin 45^\circ = 48.01\text{ mm}$; $d = 2(30.0) - (67.9)\cos 45^\circ = 11.99\text{ mm}$
>
> **Answer:** $x = 48.01$ mm; $d = 11.99$ mm

### NDTP5

A machined pump shaft has diameter specification $50.00 \pm 0.15\text{ mm}$ ($\text{Tolerance} = 0.30\text{ mm}$). A Gage R&R study reports repeatability $\sigma_{\text{EV}} = 0.0060\text{ mm}$, reproducibility $\sigma_{\text{AV}} = 0.0030\text{ mm}$, and true part-to-part standard deviation $\sigma_{\text{part}} = 0.0400\text{ mm}$.

> [!question]- Part 1. Find the combined Gage R&R standard deviation $\sigma_{\text{gage}}$ and total observed standard deviation $\sigma_{\text{total}}$ in $\text{mm}$.
> **Hint**
>
> Combine variances in quadrature: $\sigma_{\text{gage}} = \sqrt{\sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2}$ and $\sigma_{\text{total}} = \sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{gage}}^2}$.
>
> **Work**
>
> $\sigma_{\text{gage}} = \sqrt{ 0.0060^2 + 0.0030^2} = 0.00671\text{ mm}$; $\sigma_{\text{total}} = \sqrt{ 0.0400^2 + 0.00671^2} = 0.04056\text{ mm}$
>
> **Answer:** $sigma_gage = 0.006708$ mm; $sigma_total = 0.04056$ mm

> [!question]- Part 2. Find $\%\text{Tolerance}$ (on a $6\sigma$ basis) and $\%\text{StudyVar}$ in $\%$.
> **Hint**
>
> $\%\text{Tol} = (6\sigma_{\text{gage}}/\text{Tol})\times 100\%$ and $\%\text{SV} = (\sigma_{\text{gage}}/\sigma_{\text{total}})\times 100\%$.
>
> **Work**
>
> $\%\text{Tol} = \frac{6(0.00671)}{ 0.30 }\times 100\% = 13.4\%$; $\%\text{SV} = \frac{ 0.00671 }{ 0.04056 }\times 100\% = 16.5\%$
>
> **Answer:** $%Tolerance = 13.42$ %; $%StudyVar = 16.54$ %

> [!question]- Part 3. Find the Number of Distinct Categories ($\text{ndc}$, truncated to an integer).
> **Hint**
>
> $\text{ndc} = \lfloor 1.41\,\sigma_{\text{part}} / \sigma_{\text{gage}} \rfloor$.
>
> **Work**
>
> $\text{ndc} = \lfloor 1.41 \times 0.0400 / 0.00671 \rfloor = \lfloor 8.41 \rfloor = 8$
>
> **Answer:** $ndc = 8.000$ categories

### NDTP6

Large incoming lots of cast brackets ($N = 4000$) are inspected under a single attribute sampling plan with sample size $n = 40$ and acceptance number $c = 1$. The contract sets $\text{AQL} = 0.5\%$ and $\text{LTPD} = 12.0\%$.

> [!question]- Part 1. Using the exact binomial distribution, find the probability of acceptance $P_a(\text{AQL})$ and producer's risk $\alpha$ (both in $\%$).
> **Hint**
>
> For $c = 1$, $P_a(p) = (1-p)^n + n p (1-p)^{n-1}$ and $\alpha = 1 - P_a(\text{AQL})$.
>
> **Work**
>
> $P_a(0.005) = (1-0.005)^{ 40 } + 40(0.005)(1-0.005)^{ 40-1} = 98.28\%$; $\alpha = 100\% - 98.28\% = 1.72\%$
>
> **Answer:** $Pa(AQL) = 98.28$ %; $alpha = 1.719$ %

> [!question]- Part 2. Find the consumer's risk $\beta$ at the LTPD in $\%$.
> **Hint**
>
> $\beta = P_a(\text{LTPD})$.
>
> **Work**
>
> $\beta = (1-0.120)^{ 40 } + 40(0.120)(1-0.120)^{ 40-1} = 3.88\%$
>
> **Answer:** $beta = 3.883$ %

> [!question]- Part 3. Under rectifying inspection ($100\%$ screening of rejected lots), find the Average Outgoing Quality $\text{AOQ}$ (in $\%$) when incoming lots average $p = 2.0\%$ defective.
> **Hint**
>
> Compute $P_a(p)$ at $p = 0.020$, then $\text{AOQ} \approx P_a(p) \cdot p$.
>
> **Work**
>
> $P_a(0.020) = 0.8095$; $\text{AOQ} = (0.8095)(2.0\%) = 1.62\%$
>
> **Answer:** $AOQ = 1.619$ %

### NDTP7

During Liquid Penetrant Testing (PT), a dye penetrant with surface tension $\gamma = 24.0\text{ mN/m}$ wets a clean metal surface at a contact angle of $\theta = 35^\circ$ and enters a tight surface-breaking fatigue crack of effective radius $r = 6.0\,\mu\text{m}$.

> [!question]- Part 1. Find the capillary driving pressure $\Delta P$ pulling penetrant into the crack in $\text{kPa}$.
> **Hint**
>
> $\Delta P = 2\gamma \cos\theta / r$ (convert $\gamma$ to $\text{N/m}$, $r$ to $\text{m}$, and Pa to $\text{kPa}$).
>
> **Work**
>
> $\Delta P = \frac{2(24.0 \times 10^{-3})\cos 35^\circ}{ 6.0 \times 10^{-6}} \div 1000 = 6.55\text{ kPa}$
>
> **Answer:** $Delta P = 6.553$ kPa


## Terms

> [!question]- NDTT1. Distinguish an indication, a discontinuity, and a defect in NDT codes
> An indication is any NDT response (false, non-relevant, or relevant); a discontinuity is a physical interruption in the material; a defect is a discontinuity that exceeds the governing code acceptance criteria and requires rejection or repair.

> [!question]- NDTT2. ASNT SNT-TC-1A Levels I, II, and III personnel certification roles
> Level I performs routine tests under supervision (cannot accept/reject); Level II calibrates equipment, interprets indications against codes, and signs accept/reject reports; Level III writes and approves NDT procedures and examines Level I/II staff.

> [!question]- NDTT3. ASME BPVC Section V versus construction codes (ASME Sec. VIII, AWS D1.1, ASME B31.3)
> ASME Section V specifies how to perform each NDT method (equipment, calibration, sensitivity), whereas construction codes such as ASME Section VIII and AWS D1.1 define the acceptance criteria (what discontinuity sizes are acceptable or rejectable).

> [!question]- NDTT4. Six sequential steps of Liquid Penetrant Testing (PT) and the role of the developer
> 1. Pre-cleaning and drying, 2. Penetrant application and dwell time, 3. Excess surface penetrant removal, 4. Developer application, 5. Inspection (white light or UV-A at 365 nm), 6. Post-cleaning. The developer pulls trapped dye back out via reverse capillary bleed-out and provides high contrast.

> [!question]- NDTT5. Magnetic flux leakage field in Magnetic Particle Testing (MT)
> When magnetic flux inside a ferromagnetic part hits a surface or shallow subsurface flaw (low permeability gap), flux arches out into the air as a leakage field with local N/S poles that attract and hold fine iron particles along the flaw.

> [!question]- NDTT6. Lift-off in Eddy Current Testing (ET)
> The air gap between the eddy current probe face and the conductive test surface. Lift-off strongly shifts probe impedance, making it a noise source during crack testing but a direct non-contact gauge for measuring paint or anodized coating thickness.

> [!question]- NDTT7. Image Quality Indicator (IQI / penetrameter) and the ASME 2-2T quality level
> A small reference plaque or wire set placed on the source side to verify radiographic contrast and resolution. The 2-2T level means the plaque thickness is 2% of weld thickness and the 2T-diameter hole must be clearly visible on the radiograph.

> [!question]- NDTT8. Ultrasonic A-scan, B-scan, and C-scan display modes
> A-scan plots echo amplitude versus time/distance; B-scan shows a cross-sectional depth profile along a scan line; C-scan maps echo amplitude in a top-down plan view (ideal for laminates and corrosion mapping).

> [!question]- NDTT9. Acoustic Emission (AE) testing and hydrostatic proof testing
> AE is a passive NDT method whose bonded sensors listen for high-frequency stress waves emitted only by actively growing cracks under load. Hydrostatic proof testing fills a pressure vessel with incompressible water (typically 1.3 times MAWP in modern ASME Sec. VIII Div. 1) to verify integrity and leak tightness.

> [!question]- NDTT10. Repeatability (EV), Reproducibility (AV), and Average Outgoing Quality Limit (AOQL)
> Repeatability (EV) is within-operator instrument variation; Reproducibility (AV) is between-operator variation on the same parts. AOQL is the worst-case peak average defective fraction shipped to the customer under rectifying inspection regardless of incoming lot quality.


## Theory check

> [!question]- NDTC1. Why does Magnetic Particle Testing (MT) fail on aluminum and 304/316 austenitic stainless steel, and what surface NDT replaces it?
> MT works strictly on ferromagnetic materials. Aluminum, copper, titanium, and 304/316 austenitic stainless steels (FCC structure) are non-ferromagnetic, so they cannot sustain a magnetic flux leakage field. Use Liquid Penetrant Testing (PT) or Eddy Current Testing (ET) instead.

> [!question]- NDTC2. Which flaw orientation is detected by MT circular magnetization versus longitudinal magnetization, and how do AC and DC currents differ?
> Flux leakage peaks when flux crosses a crack at 90 degrees. Circular magnetization (head shot or central conductor) detects longitudinal flaws parallel to the axis, while longitudinal magnetization (coil or yoke) detects transverse flaws. AC concentrates at the surface (skin effect) for fine surface cracks, while rectified DC penetrates up to about 3 mm for subsurface flaws.

> [!question]- NDTC3. Why is an optical emission spectrometer NOT classified as NDT, and what are the two main physical limits of Liquid Penetrant Testing (PT)?
> An optical emission spectrometer performs chemical composition analysis rather than discontinuity inspection. PT detects only discontinuities open to the surface (never buried subsurface flaws) and fails on porous materials because background pores trap dye everywhere.

> [!question]- NDTC4. How do gas porosity/slag and tungsten inclusions appear on a developed radiograph, and why?
> Gas porosity and low-density slag absorb less radiation than surrounding steel, so more photons reach the film and produce darker spots. High-density tungsten inclusions (from GTAW) and thick weld reinforcement absorb more radiation and appear as brighter (lighter) spots.

> [!question]- NDTC5. Why is a liquid couplant mandatory in Ultrasonic Testing (UT), and why is UT preferred over RT for tight internal planar cracks?
> Because of the huge acoustic impedance mismatch between steel (46.3 MRayl) and air (0.00041 MRayl), a dry air gap reflects 99.996% of ultrasonic energy; a liquid couplant (about 1.5 MRayl) raises transmission over 3000 times. UT excels at tight planar cracks and lack of fusion because an air-filled crack reflects nearly 100% of the sound beam back, whereas RT can miss tight cracks perpendicular to the beam.

> [!question]- NDTC6. Why is Radiographic Testing (RT) generally preferred over conventional UT for inspecting coarse-grained sand castings like gray cast iron or cast austenitic stainless steel?
> Graphite flakes in gray cast iron and large dendritic grains in cast austenitic stainless steel strongly scatter and attenuate high-frequency ultrasonic waves into background grass noise. RT penetrates straight through coarse grain boundaries to reveal internal shrinkage cavities and blowholes.

> [!question]- NDTC7. Why do AWS D1.1 and ASME Section VIII reject all cracks and lack of fusion while tolerating small isolated pores, and why wait 24 to 48 hours before final MT/UT on high-strength steel welds?
> Rounded porosity produces a mild stress concentration (Kt about 2 to 3), whereas sharp planar cracks and lack of fusion act as sharp notches that drive brittle fracture or fatigue. Waiting 24 to 48 hours after cooling catches delayed hydrogen-induced cold cracking (HIC) in the HAZ.

> [!question]- NDTC8. What are the AIAG Gage R&R acceptance thresholds, how do you act when reproducibility dominates repeatability, and why does rectifying AOQ drop toward zero as incoming defects approach 100%?
> AIAG classifies Gage R&R under 10% as acceptable, 10 to 30% as marginal, and over 30% as unacceptable (with ndc at least 5). When reproducibility (AV) dominates repeatability (EV), retrain inspectors and standardize fixturing rather than buying a new gauge. Under rectifying inspection, very bad lots have Pa near zero, so almost every lot is 100% screened and cleared of defects, driving AOQ = Pa * p back toward zero.
