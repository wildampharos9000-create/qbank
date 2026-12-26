---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Welding & joining processes"
drill: mfg-non-destructive-testing-ndt-weld
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - ndt
  - weld-inspection
  - casting-inspection
  - metrology-qc
  - reviewer
---

# Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish indications, discontinuities, and defects; match ASNT SNT-TC-1A Levels I to III and ASME/AWS standards.
> - Match VT, PT, MT, ET, RT, UT, AE, and proof/leak tests to alloy ferromagnetism, conductivity, grain structure, and flaw depth.
> - Compute eddy current skin depth ($\delta$) and excitation frequency ($f$).
> - Compute radiographic attenuation ($I/I_0$, HVL), unsharpness ($U_g$), and inverse-square safety distance ($d_2$).
> - Compute ultrasonic acoustic impedance ($Z$), reflection/transmission ($R,T$), straight-beam depth ($d$), and angle-beam skip geometry.
> - Apply the 10:1 gagemaker's rule, Gage R&R ($\sigma_{\text{gage}},\%\text{Tolerance},\%\text{StudyVar},\text{ndc}$), and acceptance sampling ($P_a,\alpha,\beta,\text{AOQ}$).

Full treatment, derivations, and every worked step: [[Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control]].

## 1. Terms

- **Indication, discontinuity, defect:** An **indication** is an NDT response (false, non-relevant from geometry, or relevant from a flaw). A **discontinuity** is any structural interruption. A **defect** is a discontinuity violating governing code acceptance criteria, requiring rejection or repair.
- **NDT vs. destructive/compositional tests:** NDT inspects production parts intact; destructive tests (tensile, bend, Charpy, macro-etch) qualify procedures and welders. Optical emission spectrometry checks chemistry and is not NDT.
- **ASNT SNT-TC-1A and codes:** **Level I** runs supervised scans; **Level II** calibrates, evaluates, and signs accept/reject reports; **Level III** writes procedures and examines staff. **ASME Sec. V** defines NDT methods; **ASME Sec. VIII** (pressure vessels), **ASME B31.3** (piping), **AWS D1.1** (structural steel), and **API 1104** (pipelines) set acceptance limits.

![[ndt-01-discontinuity-vs-defect-method-map.webp|420]]
*Butt-weld discontinuity zones mapped to VT, PT, MT, ET, UT, and RT depth coverage. Groover, Ch. 36; ASME Sec. V.*

- **Visual Testing (VT):** Mandatory first screen for undercut, overlap, crater cracks, and arc strikes. Direct VT requires eye access $\le 600,\text{mm}$ ($24,\text{in.}$), angle $\ge 30^\circ$, and illumination $\ge 1000,\text{lx}$ ($100,\text{fc}$) (ASME Sec. V Art. 9). Remote VT uses borescopes, fiberscopes, or videoscopes; weld gauges check legs, throat, reinforcement, and Hi-Lo alignment.
- **Liquid Penetrant Testing (PT):** Capillary dye reveals surface-breaking flaws in non-porous materials (Al, Ti, Cu, 304/316 SS, ceramics, plastics); fails on buried flaws and porous skins. Six steps: (1) pre-clean/dry, (2) apply dye ($5\text{ to }30,\text{min}$ dwell), (3) wipe excess without washing flaws, (4) apply white developer (reverse capillary bleed-out), (5) inspect under white light ($\ge 1000,\text{lx}$) or UV-A ($365,\text{nm}$, fluorescent), (6) post-clean.
- **Magnetic Particle Testing (MT):** Finds surface and shallow subsurface ($\le 3,\text{mm}$) flaws in **ferromagnetic** metals only (excludes Al, Cu, Ti, 304/316 austenitic SS). Flux leakage peaks perpendicular ($90^\circ$) to flux and vanishes parallel, requiring two perpendicular shots: **circular magnetization** (head shot, prods, central conductor) detects **longitudinal** cracks; **longitudinal magnetization** (coil, yoke) detects **transverse** cracks. AC maximizes surface sensitivity; HWDC/FWDC penetrates subsurface. Demagnetize before machining or welding (prevents arc blow).
- **Eddy Current Testing (ET):** AC coil ($100,\text{Hz}$ to several $\text{MHz}$) induces currents in conductors; flaws or alloy changes shift coil impedance ($Z=R+jX_L$). Current falls to $36.8\%$ ($1/e$) at skin depth $\delta$. Lift-off (air gap) gauges non-conductive coating thickness.

![[ndt-02-surface-ndt-physics-mt-et.webp|420]]
*MT flux-to-crack orientation rules and ET skin depth $\delta$ vs. frequency for 304 SS, 6061-T6 Al, and AISI 1020 steel. ASME Sec. V Art. 7, 8.*

- **Radiographic Testing (RT):** X-rays (shop bays, adjustable kV/mA, turns off) or gamma rays (Ir-192 for $10\text{ to }75,\text{mm}$ steel, Co-60 for $50\text{ to }200,\text{mm}$, portable, always on) expose film/detectors. Porosity and slag appear **darker**; tungsten inclusions and thick crowns appear **brighter**. Requires two-sided access and ALARA (time, distance, shielding). A **`2-2T` IQI** has thickness $2\%$ of weld thickness with a visible $2T$ hole.
- **Ultrasonic Testing (UT):** Piezoelectric probe ($0.5\text{ to }10,\text{MHz}$) inspects from one side with zero radiation, excelling at internal planar cracks and depth sizing. Liquid **couplant** is mandatory because a dry steel-air gap reflects $99.996\%$ of energy. Straight-beam longitudinal waves ($c_L\approx 5900,\text{m/s}$ in steel) check thickness/laminations; angle-beam shear waves ($c_S\approx 3230,\text{m/s}$, $45^\circ/60^\circ/70^\circ$) scan welds on a V-path. **A-scan**: amplitude vs. time; **B-scan**: cross-section; **C-scan**: plan view; **PAUT**: steered arrays; **TOFD**: crack-tip sizing.

![[ndt-03-rt-ut-volumetric-geometry.webp|420]]
*RT unsharpness and film contrast alongside UT $60^\circ$ angle-beam V-path geometry. ASME Sec. V Art. 2, 4.*

- **Acoustic Emission (AE) and proof/leak tests:** **AE** passively detects stress waves only from actively growing flaws under load. **Hydrostatic proof tests** use water at $1.3\times\text{MAWP}$ (modern ASME Sec. VIII Div. 1) or $1.5\times\text{MAWP}$ (older/piping codes); pneumatic tests pose stored-energy hazards. Bubble soap and helium mass-spectrometer tests locate pinholes.
- **Weld and casting practice:** Weld QC has three gates: before (MTRs, WPS, bevel/root gap, low-hydrogen baking, preheat), during (polarity, amps, volts, travel speed, interpass temperature, slag removal), and after ($100\%$ VT, MT/PT, RT/UT, plus **24 to 48 h hold** on high-strength steel for delayed hydrogen cold cracking). AWS D1.1 and ASME Sec. VIII reject all planar defects (cracks, incomplete fusion, incomplete penetration) of any length while tolerating small isolated pores. Coarse cast grains (gray iron, cast austenitic SS) scatter UT, so **RT** is preferred for internal casting voids.

![[ndt-04-weld-casting-ndt-decision-matrix.webp|420]]
*NDT selection matrix across ferromagnetic and non-ferromagnetic alloys, flaw geometry, and coarse-grain castings. Kalpakjian & Schmid, Ch. 36.*

- **CMM, 10:1 Rule, Gage R&R:** CMMs probe 3D GD&T features to $0.1\text{ to }1,\mu\text{m}$ with traceability to NIST or DOST-ITDI. **Repeatability (EV)** is within-operator instrument scatter; **Reproducibility (AV)** is between-operator scatter. AIAG limits: **$<10\%$ acceptable**, **$10\%\text{ to }30\%$ marginal**, **$>30\%$ unacceptable**, **$\text{ndc}\ge 5$**.
- **Acceptance sampling:** Plan $(n,c)$ accepts a lot when defectives $d\le c$ (ANSI/ASQ Z1.4, ISO 2859-1). **AQL ($p_1$)** sets **producer's risk ($\alpha$)** (rejecting good lots); **LTPD ($p_2$)** sets **consumer's risk ($\beta$)** (accepting bad lots). Rectifying inspection ($100\%$ screening of rejected lots) caps outgoing defects at **AOQL**.

![[ndt-05-gage-rr-and-oc-curve.webp|420]]
*Gage R&R tolerance share vs. AIAG $10\%/30\%$ limits and binomial OC/AOQ curves for $(n=50,c=1)$. Montgomery, Ch. 8, 15.*

## 2. Formulas

**PT and ET:** $$\Delta P=\frac{2\gamma\cos\theta}{r}, \qquad \delta=\frac{1}{\sqrt{\pi f\mu_0\mu_r\sigma}}\approx\frac{503}{\sqrt{f\mu_r\sigma}},(\text{mm})$$ $\gamma$: surface tension ($\text{N/m}$), $\theta$: contact angle ($<90^\circ$), $r$: crack radius ($\text{m}$), $f$: frequency ($\text{Hz}$), $\mu_0=4\pi\times 10^{-7},\text{H/m}$, $\mu_r$: rel. permeability, $\sigma$: conductivity ($\text{S/m}$). Inverted: $f=1/(\pi\mu_0\mu_r\sigma\delta^2)$.

**RT:** $$I=I_0 e^{-\mu x}=I_0\left(\frac{1}{2}\right)^{x/\text{HVL}}, \qquad \text{HVL}=\frac{\ln 2}{\mu}, \qquad U_g=\frac{F\cdot t}{d_0}, \qquad I_1 d_1^2=I_2 d_2^2$$ $\mu$: attenuation coeff. ($\text{mm}^{-1}$), $x,t$: thickness ($\text{mm}$), $F$: focal spot ($\text{mm}$), $d_0=\text{SFD}-t$ ($\text{mm}$), $I$: dose rate ($\text{mSv/h}$), $d$: distance ($\text{m}$). ASME Sec. V limit: $U_g\le 0.51,\text{mm}$ ($t<50,\text{mm}$).

**UT:** $$Z=\rho c, \qquad R=\left(\frac{Z_2-Z_1}{Z_2+Z_1}\right)^2, \qquad T=1-R, \qquad d=\frac{ct}{2}, \qquad \frac{\sin\theta_1}{c_1}=\frac{\sin\theta_2}{c_2}$$ $$S_{1/2}=T\tan\theta, \qquad S=2T\tan\theta, \qquad P_1=\frac{T}{\cos\theta}, \qquad x=P\sin\theta$$ 1st leg ($P\le P_1$): $d=P\cos\theta$. 2nd leg ($P_1<P\le 2P_1$): $d=2T-P\cos\theta$. $\rho$: density ($\text{kg/m}^3$), $c$: speed ($\text{m/s}$; steel $c_L\approx 5900$, $c_S\approx 3230$), $Z$: $\text{Rayl}$ ($1,\text{MRayl}=10^6,\text{Rayl}$), $t$: round-trip time ($\text{s}$), $T$: thickness ($\text{mm}$), $P$: sound path ($\text{mm}$).

**Metrology and Gage R&R:** $$\text{Resolution}\le\frac{\text{USL}-\text{LSL}}{10}, \qquad \sigma_{\text{gage}}=\sqrt{\sigma_{\text{EV}}^2+\sigma_{\text{AV}}^2}, \qquad \sigma_{\text{total}}=\sqrt{\sigma_{\text{part}}^2+\sigma_{\text{gage}}^2}$$ $$\%\text{Tolerance}=\frac{6\sigma_{\text{gage}}}{\text{USL}-\text{LSL}}\times 100\%, \qquad \%\text{StudyVar}=\frac{\sigma_{\text{gage}}}{\sigma_{\text{total}}}\times 100\%, \qquad \text{ndc}=\left\lfloor 1.41\frac{\sigma_{\text{part}}}{\sigma_{\text{gage}}}\right\rfloor$$

**Acceptance Sampling ($N\ge 10n$):** $$P_a(p)=\sum_{d=0}^{c}\binom{n}{d}p^d(1-p)^{n-d}\approx\sum_{d=0}^{c}\frac{(np)^d e^{-np}}{d!}, \qquad \alpha=1-P_a(\text{AQL}), \qquad \beta=P_a(\text{LTPD}), \qquad \text{AOQ}\approx P_a\cdot p$$

## 3. Worked answers

**1. Eddy current skin depth and frequency** Given: $f=10,\text{kHz}$; 6061-T6 Al ($\sigma=2.50\times 10^7,\text{S/m}$, $\mu_r=1.0$); AISI 1020 steel ($\sigma=6.0\times 10^6,\text{S/m}$, $\mu_r=150$); target $\delta=2.0,\text{mm}$ in Al. $$\delta_{\text{Al}}=\frac{1}{\sqrt{\pi(10^4,\text{Hz})(4\pi\times 10^{-7},\text{H/m})(1.0)(2.50\times 10^7,\text{S/m})}}=1.0066\times 10^{-3},\text{m}=\boxed{1.01,\text{mm}}$$ $$\delta_{\text{steel}}=\frac{1}{\sqrt{\pi(10^4,\text{Hz})(4\pi\times 10^{-7},\text{H/m})(150)(6.0\times 10^6,\text{S/m})}}=1.6776\times 10^{-4},\text{m}=\boxed{0.168,\text{mm}}$$ $$f=\frac{1}{\pi(4\pi\times 10^{-7},\text{H/m})(1.0)(2.50\times 10^7,\text{S/m})(2.0\times 10^{-3},\text{m})^2}=2533,\text{Hz}=\boxed{2.53,\text{kHz}}$$

**2. Radiographic attenuation, unsharpness, and safety distance** Given: Steel $t=38.1,\text{mm}$, Ir-192 $\text{HVL}=12.7,\text{mm}$, $F=2.5,\text{mm}$, $\text{SFD}=750,\text{mm}$, $I_1=160,\text{mSv/h}$ at $d_1=1.0,\text{m}$, $I_2=0.02,\text{mSv/h}$. $$\mu=\frac{\ln 2}{12.7,\text{mm}}=\boxed{0.0546,\text{mm}^{-1}}, \qquad \frac{I}{I_0}=\left(\frac{1}{2}\right)^{38.1/12.7}=\left(\frac{1}{2}\right)^3=\boxed{12.50\%}$$ $$d_0=750,\text{mm}-38.1,\text{mm}=711.9,\text{mm}, \qquad U_g=\frac{(2.5,\text{mm})(38.1,\text{mm})}{711.9,\text{mm}}=\boxed{0.134,\text{mm}},(\text{PASS},\le 0.51,\text{mm})$$ $$d_2=(1.0,\text{m})\sqrt{\frac{160,\text{mSv/h}}{0.02,\text{mSv/h}}}=(1.0,\text{m})\sqrt{8000}=\boxed{89.4,\text{m}}$$

**3. Ultrasonic impedance, straight-beam depth, and angle-beam skip** Given: Steel ($\rho=7850,\text{kg/m}^3$, $c_L=5900,\text{m/s}$), air ($1.2,\text{kg/m}^3$, $343,\text{m/s}$), water ($1000,\text{kg/m}^3$, $1480,\text{m/s}$); $t_{\text{flaw}}=10.5,\mu\text{s}$, $t_{\text{bw}}=17.0,\mu\text{s}$; $60^\circ$ probe on $T=25.0,\text{mm}$ weld, $P=64.0,\text{mm}$. $$Z_{\text{steel}}=46.315,\text{MRayl}, \quad Z_{\text{air}}=0.000412,\text{MRayl}, \quad Z_{\text{water}}=1.480,\text{MRayl}$$ $$R_{\text{air}}=\left(\frac{46.315-0.000412}{46.315+0.000412}\right)^2=99.9964\% \implies T_{\text{air}}=\boxed{0.0036\%}$$ $$R_{\text{water}}=\left(\frac{46.315-1.480}{46.315+1.480}\right)^2=88.00\% \implies T_{\text{water}}=\boxed{12.00\%}$$ $$d_{\text{flaw}}=\frac{(5900,\text{m/s})(10.5\times 10^{-6},\text{s})}{2}=\boxed{30.98,\text{mm}}, \qquad T_{\text{plate}}=\frac{(5900,\text{m/s})(17.0\times 10^{-6},\text{s})}{2}=\boxed{50.15,\text{mm}}$$ $$S_{1/2}=(25.0,\text{mm})\tan 60^\circ=\boxed{43.30,\text{mm}}, \qquad S_{\text{full}}=\boxed{86.60,\text{mm}}, \qquad P_1=\frac{25.0,\text{mm}}{\cos 60^\circ}=\boxed{50.00,\text{mm}}$$ Since $50.0,\text{mm}<P=64.0,\text{mm}<100.0,\text{mm}$ (2nd leg): $$x=(64.0,\text{mm})\sin 60^\circ=\boxed{55.43,\text{mm}}, \qquad d=2(25.0,\text{mm})-(64.0,\text{mm})\cos 60^\circ=\boxed{18.00,\text{mm}}$$

**4. Multi-stage NDT plan selection**

- (a) $45,\text{mm}$ SA-516 Gr. 70 steel weld (LOF, delayed HAZ cracks): $\boxed{\text{VT}\to\text{MT (2 perpendicular shots, 24 to 48 h hold)}\to\text{Angle-beam UT}}$.
- (b) Cast 316L (CF8M) SS pump casing (hot tears, internal shrinkage): $\boxed{\text{VT}\to\text{PT (non-magnetic)}\to\text{RT (coarse grains scatter UT)}+\text{Hydrostatic test}}$.

**5. Gage R&R evaluation** Given: Shaft $50.00\pm 0.15,\text{mm}$ ($\text{Tol}=0.30,\text{mm}$), $\sigma_{\text{EV}}=0.0040,\text{mm}$, $\sigma_{\text{AV}}=0.0030,\text{mm}$, $\sigma_{\text{part}}=0.0350,\text{mm}$. $$\sigma_{\text{gage}}=\sqrt{(0.0040)^2+(0.0030)^2}=\boxed{0.00500,\text{mm}}, \qquad \sigma_{\text{total}}=\sqrt{(0.0350)^2+(0.00500)^2}=\boxed{0.03536,\text{mm}}$$ $$\%\text{Tolerance}=\frac{6(0.00500,\text{mm})}{0.30,\text{mm}}\times 100\%=\boxed{10.00\%}, \qquad \%\text{StudyVar}=\frac{0.00500}{0.03536}\times 100\%=\boxed{14.14\%}$$ $$\text{ndc}=\left\lfloor 1.41\left(\frac{0.0350}{0.00500}\right)\right\rfloor=\lfloor 9.87\rfloor=\boxed{9},(\ge 5); \qquad \boxed{\text{Marginal / conditional}},(\text{cut }\sigma_{\text{EV}}\text{ first})$$

**6. Single acceptance sampling plan** Given: $N=4000$, $n=50$, $c=1$, $\text{AQL}=0.01$, $\text{LTPD}=0.08$, $p=0.03$. $$P_a(0.01)=(0.99)^{50}+50(0.01)(0.99)^{49}=0.60501+0.30556=\boxed{91.06\%}, \qquad \alpha=1-0.91057=\boxed{8.94\%}$$ $$\beta=P_a(0.08)=(0.92)^{50}+50(0.08)(0.92)^{49}=0.01547+0.06725=\boxed{8.27\%}$$ $$P_a(0.03)=(0.97)^{50}+50(0.03)(0.97)^{49}=0.55528 \implies \text{AOQ}(0.03)=(0.55528)(0.03)=\boxed{1.67\%}$$

## 4. Traps

- **Discontinuity vs. defect:** A discontinuity becomes a defect only when it violates governing code acceptance criteria.
- **Spectrometer as NDT:** Optical emission spectrometry is compositional testing, not NDT.
- **MT on non-ferromagnetic alloys:** MT fails on Al, Cu, Ti, and 304/316 austenitic SS; use PT or ET.
- **PT on buried or porous flaws:** PT detects only surface-breaking flaws in non-porous surfaces.
- **Reversed MT orientation:** Circular magnetization finds longitudinal cracks; longitudinal magnetization (coil/yoke) finds transverse cracks.
- **ET skin depth and $\mu_r$:** Depth scales as $1/\sqrt{f}$ (doubling $\delta$ cuts $f$ by $4\times$); omitting $\mu_r$ on steel overestimates $\delta$ by $10\times\text{ to }20\times$.
- **Reversed RT contrast:** Porosity and slag appear darker; tungsten inclusions and thick crowns appear brighter.
- **RT vs. UT selection:** UT finds tight internal planar cracks from one side; RT finds volumetric voids and handles coarse-grained sand castings.
- **RT unsharpness and inverse-square law:** Use $d_0=\text{SFD}-t$ (not $\text{SFD}$) in $U_g=Ft/d_0$, and take the square root in $d_2=d_1\sqrt{I_1/I_2}$.
- **Missing factor of 2 in UT depth:** Pulse-echo depth is $d=ct/2$, not $ct$; use $c_L\approx 5900,\text{m/s}$ (straight) and $c_S\approx 3230,\text{m/s}$ (angle).
- **Gage R&R quadrature and EV vs. AV:** Combine $\sigma_{\text{EV}}$ and $\sigma_{\text{AV}}$ in quadrature, not linearly. EV is instrument scatter; AV is operator scatter.
- **Swapped $\alpha$ and $\beta$:** Producer's risk $\alpha=1-P_a(\text{AQL})$ rejects good lots; consumer's risk $\beta=P_a(\text{LTPD})$ accepts bad lots.
