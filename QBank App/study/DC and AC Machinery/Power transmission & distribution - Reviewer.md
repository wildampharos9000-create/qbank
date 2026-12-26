---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: DC and AC Machinery
topic: "Power transmission & distribution"
drill: dcm-power-transmission-and-distribution
board-subject: MESL
tags:
  - dc-and-ac-machinery
  - power-transmission
  - reviewer
---

# Power transmission & distribution - Reviewer

> [!abstract] What this lesson asks for
> - Identify Philippine 60 Hz voltage tiers, feeders vs. distributors, ACSR conductors, and distribution topologies.
> - Scale copper volume with voltage and power factor; apply Kelvin's law and economical PF correction.
> - Compute line constants ($R, L, C$), short-line regulation and efficiency, medium-line $ABCD$ constants, and Ferranti rise.
> - Calculate corona critical voltages ($V_c, V_v$), air density factor $\delta$, and Peek's corona loss.
> - Solve suspension string efficiency, level/unequal parabolic sag, wind/ice sag, cable radial stress, and DC distributor drop.

Full treatment, derivations, and every worked step: [[Power transmission & distribution]].

## 1. Terms

- **Philippine 60 Hz tiers (NGCP/PEC):** Generation $11\text{ to }24\text{ kV}$; bulk transmission $500, 230\text{ kV}$; subtransmission $138, 69\text{ kV}$; primary feeders $34.5, 13.8\text{ kV}$; secondary $230\text{ V}$ (1-ph) and $400/230\text{ V}$ (3-ph).

![[ptd-01-power-system-layout.webp|420]]
*60 Hz AC power system architecture with Philippine voltage tiers. Adapted from Theraja Ch. 41, pp. 1603-1605.*

- **Feeder, distributor, service mains:** A **feeder** has no intermediate tappings and is sized for ampacity. A **distributor** has tapped loads along its run and is sized for voltage drop ($\pm 5\%$ to $\pm 6\%$). **Service mains** link the distributor to the meter.
- **ACSR:** Galvanized steel core (tensile strength) wrapped in stranded aluminum (AC current); its larger diameter than equal-resistance copper raises corona inception voltage.
- **Kelvin's law:** Economical conductor area occurs where annual capital charge (interest and depreciation) equals annual $I^2R$ loss cost.
- **Skin and proximity effects:** Under AC, internal flux crowds current toward the surface, raising $R_{\text{AC}} > R_{\text{DC}}$ (stronger with higher frequency, diameter, permeability, and conductivity). Proximity effect is current crowding from an adjacent conductor's field.
- **Transposition:** Rotating unsymmetrical phase positions along a line so all three phases share equal average $L$ and $C$.
- **Line classes (50/60 Hz):** Short ($<80\text{ km}$, neglect $C$), medium ($80\text{ to }240\text{ km}$, Nominal-T or Nominal-$\pi$), long ($>240\text{ km}$, distributed hyperbolic model).
- **Ferranti effect:** Leading charging current through series inductance makes $V_R > V_S$ on lightly loaded medium/long lines; countered with shunt reactors.
- **Corona:** Air ionization when surface gradient exceeds $g_0 = 21.1\text{ kV}_{\text{rms}}/\text{cm}$ ($30\text{ kV}_{\text{max}}/\text{cm}$ at $25^\circ\text{C}$, $76\text{ cm Hg}$), causing violet glow, hissing, ozone, power loss, and radio interference. Suppressed using ACSR, hollow, or bundled conductors.
- **Overhead insulators:** **Pin** ($\le 33\text{ kV}$); **suspension** ($\sim 11\text{ kV}$/disc strings, $33\text{ to }500+\text{ kV}$); **strain** (horizontal dead-end/corner strings); **shackle** ($<1\text{ kV}$).
- **String efficiency:** Ratio of phase voltage to $n$ times line-end disc voltage; always $<100\%$ under AC due to pin-to-tower shunt capacitance $C_s$. Improved by longer cross-arms, capacitance grading, or guard rings.
- **Catenary and sag:** A hanging wire forms a catenary (parabola if sag $<10\%$ of span). Sag keeps tension safe under cold contraction, wind, and ice.
- **Distribution and traction:** **Radial** (single path), **ring-main** (closed loop, lower drop, fault isolation), **interconnected** (multiple substations). Electric railcars collect overhead power via a pneumatic **pantograph**.

## 2. Formulas

### Scaling, economics, and line constants

- Line current and copper volume: $I = \frac{P}{\sqrt{3},V_L\cos\phi}$; fixed $\%$ loss $\mathcal{V}\propto\frac{1}{V_L^2\cos^2\phi}$ ($75\%$ saving at $2V_L$); fixed current density $\mathcal{V}\propto\frac{1}{V_L\cos\phi}$ ($50\%$ saving at $2V_L$).
- Kelvin's law and economical PF ($A =$ demand tariff/kVA-yr, $C =$ capacitor cost/kVAR-yr): $$A_{\text{opt}}=\sqrt{\frac{C_2}{C_1}}, \qquad \sin\phi_{2,\text{opt}}=\frac{C}{A}, \qquad \cos\phi_{2,\text{opt}}=\sqrt{1-(C/A)^2}$$
- 3-phase constants per meter ($D_{\text{eq}}=\sqrt[3]{D_{12}D_{23}D_{31}}$, solid-wire GMR $r'=0.7788,r$): $$L=2\times 10^{-7}\ln!\left(\frac{D_{\text{eq}}}{r'}\right)\ \text{H/m}, \qquad C=\frac{2\pi\varepsilon_0}{\ln(D_{\text{eq}}/r)}=\frac{0.0556\times 10^{-9}}{\ln(D_{\text{eq}}/r)}\ \text{F/m}$$

### Short and medium lines

![[ptd-02-short-line-phasor.webp|420]]
*Short-line and Nominal-$\pi$ models with lagging-PF phasor diagram. Adapted from Theraja Ch. 41, pp. 1618, 1632.*

- Short line ($+$ lag, $-$ lead), regulation ($V_{R0}=V_S$ short; $V_S/|A|$ medium/long), and efficiency: $$\mathbf{V}_S=\mathbf{V}R+\mathbf{I}(R+jX_L), \qquad V_S\approx V_R+I(R\cos\phi_R\pm X_L\sin\phi_R)$$ $$\%\text{Reg}=\frac{V{R0}-V_R}{V_R}\times 100\%, \qquad \eta_{\text{tx}}=\frac{P_R}{P_R+3I^2 R}\times 100\%$$
- $ABCD$ constants ($\mathbf{V}_S=A\mathbf{V}_R+B\mathbf{I}_R$, $\mathbf{I}_S=C\mathbf{V}_R+D\mathbf{I}_R$, $A=D$, $AD-BC=1$): Short ($1,Z,0$); Nominal-T ($1+\frac{YZ}{2},Z(1+\frac{YZ}{4}),Y$); Nominal-$\pi$ ($1+\frac{YZ}{2},Z,Y(1+\frac{YZ}{4})$). Ferranti rise: $\Delta V\approx\frac{1}{2}\omega^2 LCl^2 V_S$.

### Corona

- Air density ($b$ in $\text{cm Hg}$, $t$ in $^\circ\text{C}$), critical voltages ($r,D$ in $\text{cm}$, foul $V_{c,\text{foul}}=0.80,V_c$), and Peek's loss ($f$ in $\text{Hz}$, $V,V_c$ in $\text{kV}_{\text{rms}}/\text{ph}$; 3-phase $=3P_c$): $$\delta=\frac{3.92,b}{273+t}, \qquad V_c=21.1,m_0\delta r\ln!\left(\frac{D}{r}\right)\ \text{kV/phase}$$ $$V_v=21.1,m_v\delta r!\left(1+\frac{0.3}{\sqrt{\delta r}}\right)\ln!\left(\frac{D}{r}\right)\ \text{kV/phase}$$ $$P_c=\frac{241}{\delta}(f+25)\sqrt{\frac{r}{D}}(V-V_c)^2\times 10^{-5}\ \text{kW/km/phase}$$

### Insulators and sag

![[ptd-04-insulator-string.webp|420]]
*Four-disc suspension insulator capacitance network and voltage split ($k=C_m/C_s=10$). Adapted from Theraja Ch. 41, pp. 1656-1657.*

- String efficiency ($m=C_s/C_m=1/k$): $\eta_{\text{string}}=\frac{V}{nV_n}\times 100\%$; $V_2=V_1(1+m)$, $V_3=V_1(1+3m+m^2)$, $V_4=V_1(1+6m+5m^2+m^3)$.
- Level sag ($L=$ full span, $l=L/2$, $T=\sigma_{\text{ult}}A/\text{FS}$): $d=\frac{wL^2}{8T}=\frac{wl^2}{2T}$.
- Unequal towers ($h=h_2-h_1$): $x_1=\frac{L}{2}-\frac{Th}{wL}$, $x_2=L-x_1$, $d_1=\frac{wx_1^2}{2T}$.
- Ice ($t_i,\rho_i$) and wind ($p_w$) on wire diameter $D_c$: $$w_i=\rho_i\pi t_i(D_c+t_i), \quad w_w=p_w(D_c+2t_i), \quad w_t=\sqrt{(w+w_i)^2+w_w^2}$$ $$d_{\text{slant}}=\frac{w_t L^2}{8T}, \qquad d_v=d_{\text{slant}}\cos\theta=\frac{(w+w_i)L^2}{8T}, \qquad \tan\theta=\frac{w_w}{w+w_i}$$

![[ptd-05-sag-unequal-wind.webp|420]]
*(a) Unequal river-crossing span; (b) radial ice coating and wind-ice force triangle. Adapted from Theraja Ch. 41, pp. 1664-1668.*

### Underground cables and DC distributors

- Single-core cable ($r_1=$ core, $r_2=$ sheath): $R_{\text{ins}}=\frac{\rho}{2\pi l}\ln(r_2/r_1)$, $g_{\max}=\frac{V}{r_1\ln(r_2/r_1)}$, optimum $r_2/r_1=e\approx 2.718$. 3-core belted: $C_n=C_s+3C_1$.
- Uniform 2-wire DC distributor ($I=il$, $R_{\text{loop}}=2R_{\text{single}}$): $\Delta V_{\text{one end}}=\frac{1}{2}IR_{\text{loop}}$, $\Delta V_{\text{both ends}}=\frac{1}{8}IR_{\text{loop}}$.

![[ptd-06-cable-and-distributor.webp|420]]
*(a) Cable radial dielectric stress at $r_2/r_1=e$; (b) uniform 2-wire DC distributor voltage drop. Adapted from Theraja Ch. 40, p. 1575; Ch. 41, p. 1646.*

## 3. Worked answers

**1. Short 3-phase line (Theraja Ex. 41.16).** Given: $20\text{ km}$, $10\text{ MW}$, $11\text{ kV}$, $r=0.02\ \Omega/\text{km}$, $x=0.07\ \Omega/\text{km}$, at (i) $0.707$ lag and (ii) $0.90$ lag.

- $V_R=11{,}000/\sqrt{3}=6{,}350.85\text{ V/ph}$; $R=0.40\ \Omega$, $X_L=1.40\ \Omega$
- (i) $I_1=\frac{10\times 10^6}{\sqrt{3}(11{,}000)(0.707)}=742.38\text{ A}$; $\mathbf{V}_{S1}=6{,}350.85+742.38(0.707-j0.7072)(0.40+j1.40)=7{,}295.83+j524.80\text{ V}\implies V_{S1}=7{,}314.68\text{ V}$
- $\%\text{Reg}_1=\frac{7{,}314.68-6{,}350.85}{6{,}350.85}\times 100\%=\boxed{15.18\%}$; $P_{\text{loss},1}=3(742.38)^2(0.40)=661.36\text{ kW}\implies\eta_1=\boxed{93.80\%}$
- (ii) $I_2=\frac{10\times 10^6}{\sqrt{3}(11{,}000)(0.90)}=583.18\text{ A}$; $V_{S2}=|6{,}350.85+583.18(0.90-j0.4359)(0.40+j1.40)|=6{,}945.60\text{ V}$
- $\%\text{Reg}_2=\boxed{9.36\%}$; $P_{\text{loss},2}=408.12\text{ kW}\implies\eta_2=\boxed{96.08\%}$

**2. Corona (Theraja Ex. 41.34).**[^1] Given: $60\text{ Hz}$, $132\text{ kV}$, $d=1.9\text{ cm}$, $D=3.81\text{ m}$, $t=44^\circ\text{C}$, $b=73.7\text{ cm Hg}$, $m_0=0.80$, $m_v=0.66$.

- $r=0.95\text{ cm}$, $D=381\text{ cm}$, $\ln(D/r)=5.9941$, $\delta=\frac{3.92(73.7)}{273+44}=0.9114$
- $V_c=21.1(0.80)(0.9114)(0.95)(5.9941)=\boxed{87.60\text{ kV/phase}}$ ($151.73\text{ kV}$ L-L)
- $V_v=21.1(0.66)(0.9114)(0.95)!\left(1+\frac{0.3}{\sqrt{0.9114\times 0.95}}\right)(5.9941)=\boxed{95.57\text{ kV/phase}}$ ($165.54\text{ kV}$ L-L)
- $V_{\text{ph}}=132/\sqrt{3}=76.21\text{ kV}<V_c$ (no fair-weather corona); $V_{c,\text{foul}}=0.80(87.60)=70.08\text{ kV}$
- $P_c=\frac{241}{0.9114}(85)\sqrt{\frac{0.95}{381}}(76.21-70.08)^2\times 10^{-5}=0.422\text{ kW/km/ph}\implies P_{c,3\phi}=\boxed{1.27\text{ kW/km}}$

**3. Four-disc insulator string (Theraja Ex. 41.48).**[^2] Given: $66\text{ kV}$, $n=4$, $k=C_m/C_s=10$ ($m=0.10$).

- $V=66/\sqrt{3}=38.105\text{ kV}$; $(1+1.100+1.310+1.651)V_1=5.061,V_1=38.105\text{ kV}$
- $V_1=\boxed{7.53\text{ kV}}$, $V_2=\boxed{8.28\text{ kV}}$, $V_3=\boxed{9.86\text{ kV}}$, $V_4=\boxed{12.43\text{ kV}}$
- $\eta_{\text{string}}=\frac{38.105}{4(12.431)}\times 100\%=\boxed{76.64\%}$

**4. Wind sag (Theraja Ex. 41.54).**[^3] Given: $L=200\text{ m}$, $A=1.29\text{ cm}^2$, $w=1{,}170\text{ kg/km}$, $\sigma_{\text{ult}}=4{,}218\text{ kgf/cm}^2$, $\text{FS}=5$, $p_w=122\text{ kgf/m}^2$.

- $T=(4{,}218/5)(1.29)=1{,}088.24\text{ kgf}$, $w=1.170\text{ kgf/m}$, $D_c=\sqrt{4(1.29)/\pi}=0.012816\text{ m}$
- $w_w=122(0.012816)=1.5635\text{ kgf/m}\implies w_t=\sqrt{1.170^2+1.5635^2}=1.9528\text{ kgf/m}$
- $d_{\text{slant}}=\frac{1.9528(200)^2}{8(1{,}088.24)}=\boxed{8.97\text{ m}}$ ($\theta=53.19^\circ$); $d_v=8.972\cos 53.19^\circ=\boxed{5.38\text{ m}}$

**5. Unequal towers (Theraja Ex. 41.56).** Given: $h_1=30\text{ m}$, $h_2=90\text{ m}$, $L=500\text{ m}$, $T=1{,}600\text{ kgf}$, $w=1.5\text{ kgf/m}$.

- $x_1=250-\frac{1{,}600(60)}{1.5(500)}=122.0\text{ m}$; $d_1=\frac{1.5(122.0)^2}{2(1{,}600)}=6.98\text{ m}\implies\text{Min clearance}=30.0-6.98=\boxed{23.02\text{ m}}$
- $x_{\text{mid}}=250-122=128.0\text{ m}$; $y_{\text{mid}}=\frac{1.5(128.0)^2}{2(1{,}600)}=7.68\text{ m}\implies\text{Mid-span}=\boxed{30.70\text{ m}}$

**6. Uniform 2-wire DC distributor (Theraja Ex. 40.2).**[^4] Given: $l=200\text{ m}$, $i=2\text{ A/m}$, single wire $r=0.3\ \Omega/\text{km}$.

- $I=2(200)=400\text{ A}$; $R_{\text{loop}}=2(0.3)(0.200)=0.12\ \Omega$
- One end: $\frac{1}{2}(400)(0.12)=\boxed{24.0\text{ V}}$; both ends: $\frac{1}{8}(400)(0.12)=\boxed{6.0\text{ V}}$

## 4. Traps

1. **Full span $L$ vs. half-span $l$:** Using $wL^2/(2T)$ with full span $L$ gives $4\times$ the true sag; use $wL^2/(8T)$.
2. **Diameter vs. radius in corona:** $V_c$ and $V_v$ take radius $r=d/2$ in $\text{cm}$, never diameter $d$.
3. **Line vs. phase voltage:** Short-line drops, corona $V_c$, and string voltage $V$ use $V_{\text{ph}}=V_L/\sqrt{3}$; multiply single-phase $I^2R$ and $P_c$ by $3$.
4. **Vector wind and ice loads:** Combine as $\sqrt{(w+w_i)^2+w_w^2}$, never $w+w_i+w_w$.
5. **Slant vs. vertical sag:** Ground clearance uses $d_v=d_{\text{slant}}\cos\theta$, not $d_{\text{slant}}$.
6. **Cable insulation resistance:** $R_{\text{ins}}\propto 1/l$ (halves when length doubles), opposite to $R_{\text{cond}}\propto l$.
7. **2-wire loop resistance:** Multiply single-wire resistance by $2$ for go-and-return drop.
8. **Insulator ratio $k$ vs. $m$:** Theraja defines $k=C_m/C_s>1$; $(1+m)$ uses $m=C_s/C_m=1/k<1$.
9. **GMR $r'$ vs. outer radius $r$:** Inductance uses $r'=0.7788,r$; capacitance and corona use outer radius $r$.
10. **Copper saving basis:** Doubling voltage saves $50\%$ at constant current density and $75\%$ at constant $\%$ loss.
11. **AC string efficiency ceiling:** Always $<100\%$ under AC ($100\%$ only under DC or $C_s=0$).

[^1]: Theraja Ch. 41, p. 1643 plugs $r=1.9\text{ cm}$ instead of $0.95\text{ cm}$, giving $V_c=155.3\text{ kV/ph}$, $V_v=157.5\text{ kV/ph}$.

[^2]: Theraja Ch. 41, p. 1657 prints $1561/1000,V_1$ instead of $1651/1000,V_1$, giving $V_1=7.66\text{ kV}$, $V_4=11.96\text{ kV}$, $\eta=79.6\%$.

[^3]: Theraja Ch. 41, p. 1666 rounds intermediates to $d_{\text{slant}}=8.96\text{ m}$, $d_v=5.3\text{ m}$.

[^4]: Theraja Ch. 40, p. 1576 uses single-wire $0.06\ \Omega$ instead of loop $0.12\ \Omega$, giving $12\text{ V}$ and $3\text{ V}$.
