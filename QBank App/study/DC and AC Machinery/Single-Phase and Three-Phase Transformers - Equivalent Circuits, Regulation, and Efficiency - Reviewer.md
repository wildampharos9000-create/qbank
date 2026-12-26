---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: DC and AC Machinery
topic: "Transformers"
drill: dcm-single-phase-and-three-phase
board-subject: MESL
tags:
  - dc-and-ac-machinery
  - transformers
  - reviewer
---

# Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish core-type and shell-type construction, apply the EMF equation, check $V/f$ saturation, and decompose no-load current.
> - Extract equivalent-circuit parameters from OC (LV) and SC (HV) tests, refer impedances across $a=N_1/N_2$, and compute $\%Z$ fault current.
> - Solve voltage regulation at lagging, unity, and leading PF, plus $\text{VR}_{\max}$ and $\text{VR}=0$.
> - Separate hysteresis and eddy-current core losses, find commercial efficiency and $x_{\max}$, and compute 24-hour all-day efficiency.
> - Analyze autotransformers, parallel load sharing, three-phase banks, open-delta ($V$-$V$) derating, and CT/PT safety.

Full treatment, derivations, and every worked step: [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency]].

## 1. Terms

- **Core-type vs. shell-type:** Core-type has two limbs, one flux loop, and concentric LV/HV coils. Shell-type has three limbs (center limb double area), sandwiched coils, and two parallel flux paths ($\Phi_m/2$ each outer limb) for stronger short-circuit bracing.
- **Laminations and stacking factor ($k_s$):** $3\%$ to $4\%$ silicon cuts hysteresis loss; thin varnished sheets ($0.30\text{ to }0.50\text{ mm}$) cut eddy loss ($P_e\propto t^2$). Net iron area $A_c=k_s A_{\text{gross}}$, $k_s\approx 0.90$.
- **Turns ratio ($a$ vs. $K$):** IEEE/ANSI uses $a=N_1/N_2=V_1/V_2$; Theraja uses $K=N_2/N_1=1/a$. HV-side impedances are always larger.
- **No-load current ($I_0$):** $2\%$ to $5\%$ of full-load current at $\cos\phi_0\approx 0.15\text{ to }0.35$ lag. Splits into $I_w$ (in phase with $V_1$, core loss) and $I_\mu$ (in phase with $\Phi_m$, magnetizing).
- **OC and SC tests:** OC (rated $V$, LV side, HV open) measures core loss $P_i=P_{oc}$, $R_c$, and $X_m$. SC (reduced $V$, HV side, LV shorted) measures full-load copper loss $P_{\text{cu,FL}}=P_{sc}$ (if $I_{sc}=I_{\text{FL}}$), $R_e$, and $X_e$.
- **Voltage regulation (VR):** Percent change from no-load to full-load voltage at constant $V_1$ and PF. IEEE uses $V_{2,\text{FL}}$ as denominator ("regulation up"); Theraja uses $E_2$ ("regulation down"). Both share the same approximate formula.
- **kVA rating:** Losses depend on $V$ (core) and $I$ (copper), not PF, so heat rise follows kVA.
- **Commercial vs. all-day efficiency:** Commercial is instantaneous $P_{\text{out}}/P_{\text{in}}$ at steady load. All-day is 24-hour energy efficiency for distribution units energized continuously.
- **Autotransformer:** Single tapped winding, no isolation, conductive plus inductive transfer. Keep $V_L/V_H\ge 0.5$ since an open common winding puts $V_H$ on the load.
- **Parallel conditions:** Essential: same polarity, same no-load voltage ratio. Desirable: same $\%Z$ on own kVA base, same $X/R$ ratio.
- **Three-phase banks and open-delta ($V$-$V$):** $Y$-$Y$ (neutral shifts if unbalanced), $\Delta$-$\Delta$ (traps 3rd harmonics, allows $V$-$V$), $\Delta$-$Y$ (4-wire neutral, $\pm30^\circ$ shift), $Y$-$\Delta$ (HV step-down, $\pm30^\circ$ shift). One unit removed from $\Delta$-$\Delta$ leaves $V$-$V$ at $57.74\%$ capacity.
- **CT and PT:** PTs step voltage to $110\text{ V}$ or $120\text{ V}$ in parallel. CTs step current to $5\text{ A}$ or $1\text{ A}$ in series; never open an energized CT secondary.

![[tx-01-core-shell-and-no-load-phasor.webp|420]]
*Core-type vs. shell-type flux paths and no-load phasor diagram. Theraja Ch. 32, pp. 1118-1120, 1126.*

## 2. Formulas

**EMF, ideal ratios, and no-load** ($f$ Hz, $\Phi_m$ Wb, $B_m$ T, $A_c$ $\text{m}^2$, $P_0$ W): $$E=4.44fN\Phi_m=4.44fNB_mA_c,\quad a=\frac{N_1}{N_2}=\frac{V_1}{V_2}=\frac{I_2}{I_1},\quad \mathbf{Z}_2'=a^2\mathbf{Z}2$$ $$I_w=I_0\cos\phi_0=\frac{P_0}{V_1},\quad I\mu=\sqrt{I_0^2-I_w^2},\quad R_c=\frac{V_{oc}^2}{P_{oc}},\quad X_m=\frac{V_{oc}}{I_{oc}\sin\phi_0}$$

**Equivalent circuit, SC test, and per-unit** ($R,X,Z$ $\Omega$, $I$ A, $V$ V): $$R_{e1}=R_1+a^2R_2,\quad X_{e1}=X_1+a^2X_2,\quad Z_{e2}=Z_{e1}/a^2$$ $$Z_e=\frac{V_{sc}}{I_{sc}},\quad R_e=\frac{P_{sc}}{I_{sc}^2},\quad X_e=\sqrt{Z_e^2-R_e^2},\quad P_{\text{cu,FL}}=P_{sc}\left(\frac{I_{\text{FL}}}{I_{sc}}\right)^2$$ $$\%R=\frac{I_1R_{e1}}{V_1}\times100\%,\quad \%Z=\sqrt{(\%R)^2+(\%X)^2},\quad I_{\text{fault}}=\frac{I_{\text{FL}}}{Z_{\text{pu}}}$$

![[tx-02-equivalent-circuit-oc-sc.webp|420]]
*Approximate LV-referred equivalent circuit and OC/SC test summary. Theraja Ch. 32, pp. 1146-1152.*

**Voltage regulation** ($x=S/S_{\text{rated}}$, $+$ lag, $-$ lead): $$\Delta V_2\approx I_2(R_{e2}\cos\phi_2\pm X_{e2}\sin\phi_2),\quad \text{VR}\approx x(\%R\cos\phi\pm\%X\sin\phi)$$ $$\text{VR}_{\max}=\%Z\text{ at }\tan\phi_{\text{lag}}=X_e/R_e,\quad \text{VR}=0\text{ at }\tan\phi_{\text{lead}}=R_e/X_e$$

![[tx-03-phasor-and-regulation-vs-pf.webp|420]]
*Lagging-PF phasor projection and regulation vs. load phase angle. Theraja Ch. 32, pp. 1140-1142.*

**Losses and efficiency** ($P$ W/kW, $S$ VA/kVA, $t_k$ h): $$P_i=P_h+P_e=Af+Bf^2\quad(\text{constant }V/f)$$ $$\eta=\frac{xS_{\text{rated}}\cos\phi}{xS_{\text{rated}}\cos\phi+P_i+x^2P_{\text{cu,FL}}}\times100\%,\quad x_{\max}=\sqrt{\frac{P_i}{P_{\text{cu,FL}}}},\quad \eta_{\max}=\frac{S_{\max}\cos\phi}{S_{\max}\cos\phi+2P_i}\times100\%$$ $$\eta_{\text{all-day}}=\frac{\sum P_kt_k}{\sum P_kt_k+24P_i+\sum x_k^2P_{\text{cu,FL}}t_k}\times100\%,\quad x_k=\frac{P_k/\text{PF}_k}{S_{\text{rated}}}$$

![[tx-04-losses-and-efficiency-curves.webp|420]]
*Efficiency vs. fractional load and 24-hour energy-loss breakdown. Theraja Ch. 32, pp. 1170-1182.*

**Autotransformer, parallel sharing, and open-delta** ($V_H>V_L$ V): $$S_{\text{auto}}=S_{2\text{w}}\frac{V_H}{V_H-V_L},\quad S_{\text{cond}}=\frac{V_L}{V_H}S_{\text{auto}},\quad S_{\text{ind}}=S_{2\text{w}},\quad \text{Cu saving}=\frac{V_L}{V_H}\times100\%$$ $$\mathbf{S}_A=\mathbf{S}L\left(\frac{\mathbf{Z}B}{\mathbf{Z}A+\mathbf{Z}B}\right)^*,\quad \%Z{\text{new}}=\%Z{\text{old}}\frac{S{\text{base}}}{S{\text{unit}}}$$ $$S_{V\text{-}V}=\sqrt{3}S_{\text{unit}}=0.5774S_{\Delta\text{-}\Delta},\quad S_{\text{unit,}V\text{-}V}=\frac{S_L}{\sqrt{3}},\quad \text{Utilization}=\frac{\sqrt{3}}{2}=86.60\%$$

![[tx-05-autotransformer-and-parallel.webp|420]]
*Step-down autotransformer winding currents and parallel impedance sharing. Theraja Ch. 32, pp. 1191-1192, 1199.*

![[tx-06-three-phase-and-open-delta.webp|420]]
*Three-phase $\Delta$-$Y$ connection and $\Delta$-$\Delta$ vs. open-delta bank derating. Theraja Ch. 33, pp. 1218-1219, 1224-1225.*

## 3. Worked answers

**1. EMF and no-load** *(Theraja Ex. 32.3, 32.9a)* (a) $N_1=400$, $N_2=1000$, $A_c=60\text{ cm}^2=6.0\times10^{-3}\text{ m}^2$, $E_1=520\text{ V}$, $f=50\text{ Hz}$: $$a=400/1000=0.4000,\quad E_2=520/0.4000=\boxed{1300\text{ V}}$$ $$B_m=\frac{520\text{ V}}{4.44(50)(400)(6.0\times10^{-3})}=\boxed{0.976\text{ T}}$$ (b) $2200/200\text{ V}$, $I_0=0.60\text{ A}$, $P_0=400\text{ W}$: $$I_w=\frac{400\text{ W}}{2200\text{ V}}=\boxed{0.182\text{ A}},\quad \cos\phi_0=\frac{0.1818}{0.60}=\boxed{0.303\text{ lag}},\quad I_\mu=\sqrt{0.60^2-0.1818^2}=\boxed{0.572\text{ A}}$$

**2. OC/SC tests** *(Theraja Ex. 32.36)* $200/400\text{ V}$ ($a=0.50$); OC (LV): $200\text{ V},0.70\text{ A},70\text{ W}$; SC (HV): $15\text{ V},10\text{ A},85\text{ W}$; load $5\text{ kW}$, $0.80$ lag: $$\cos\phi_0=\frac{70}{200(0.70)}=0.5000,\quad R_c=\frac{200}{0.3500}=\boxed{571.4\ \Omega},\quad X_m=\frac{200}{0.6062}=\boxed{329.9\ \Omega}$$ $$Z_{e2}=15/10=1.500\ \Omega,\quad R_{e2}=85/10^2=0.8500\ \Omega,\quad X_{e2}=\sqrt{1.5^2-0.85^2}=1.236\ \Omega$$ $$R_{e1}=0.5^2(0.8500)=\boxed{0.2125\ \Omega},\quad X_{e1}=0.5^2(1.236)=\boxed{0.3090\ \Omega}$$ $$I_2=\frac{5000}{400(0.80)}=15.625\text{ A},\quad V_2=400-15.625[0.85(0.80)+1.236(0.60)]=\boxed{377.8\text{ V}}$$

**3. Voltage regulation** *(Theraja Ex. 32.23, extended)* $\%R=2.5\%$, $\%X=5.0\%$: $$\text{VR}_{0.8\text{ lag}}=2.5(0.8)+5.0(0.6)=\boxed{+5.00\%},\quad \text{VR}_{\text{unity}}=\boxed{+2.50\%},\quad \text{VR}_{0.8\text{ lead}}=2.0-3.0=\boxed{-1.00\%}$$ $$\text{VR}_{\max}=\sqrt{2.5^2+5.0^2}=\boxed{5.59\%}\text{ at }\cos(\arctan 2.0)=\boxed{0.447\text{ lag}},\quad \text{PF}_{\text{zero}}=\cos(\arctan 0.5)=\boxed{0.894\text{ lead}}$$

**4. Loss separation and efficiency** *(Theraja Ex. 32.29, 32.61)*[^1] (a) $52\text{ W}$ at $40\text{ Hz}$, $90\text{ W}$ at $60\text{ Hz}$ (constant $B_m$): $$B=\frac{90/60-52/40}{60-40}=0.0100\text{ W/Hz}^2,\quad A=1.30-40(0.0100)=0.9000\text{ W/Hz}$$ $$P_h(50)=0.9000(50)=\boxed{45.0\text{ W}},\quad P_e(50)=0.0100(50^2)=\boxed{25.0\text{ W}}$$ (b) $150\text{ kVA}$, $P_i=1.4\text{ kW}$, $P_{\text{cu,FL}}=1.6\text{ kW}$: $$x_{\max}=\sqrt{1.4/1.6}=0.9354,\quad S_{\max}=0.9354(150)=\boxed{140.3\text{ kVA}},\quad \eta_{\max}=\frac{140.31}{140.31+2.8}\times100\%=\boxed{98.04\%}$$ $$\eta(0.5,,0.8\text{ lead})=\frac{0.5(150)(0.80)}{60+1.4+0.25(1.6)}\times100\%=\boxed{97.09\%}$$

**5. All-day efficiency** *(Theraja Ex. 32.78)* $500\text{ kVA}$, $P_{\text{cu,FL}}=4.5\text{ kW}$, $P_i=3.5\text{ kW}$; $400\text{ kW}$ ($0.80$ PF, $6\text{ h}$), $300\text{ kW}$ ($0.75$ PF, $10\text{ h}$), $100\text{ kW}$ ($0.80$ PF, $4\text{ h}$), no-load ($4\text{ h}$): $$E_{\text{out}}=6(400)+10(300)+4(100)=5800\text{ kWh},\quad E_{\text{iron}}=24(3.5)=84.00\text{ kWh}$$ $$E_{\text{cu}}=6(4.5)(1.0^2)+10(4.5)(0.8^2)+4(4.5)(0.25^2)=56.925\text{ kWh}$$ $$\eta_{\text{all-day}}=\frac{5800}{5800+84.00+56.925}\times100\%=\boxed{97.63\%}$$

**6. Autotransformer and parallel sharing** *(Theraja Ex. 32.94, 32.102)*[^2] (a) $100\text{ kVA}$, $11500/2300\text{ V}$ to $13800/11500\text{ V}$: $$S_{\text{auto}}=100\left(\frac{13800}{2300}\right)=\boxed{600.0\text{ kVA}},\quad S_{\text{cond}}=\frac{11500}{13800}(600)=\boxed{500.0\text{ kVA}},\quad S_{\text{ind}}=\boxed{100.0\text{ kVA}},\quad \text{Cu save}=\boxed{83.33\%}$$ (b) A ($500\text{ kVA}$, $1+j5\%$), B ($250\text{ kVA}$, $1.5+j4\%$), $\mathbf{S}_L=750\angle36.87^\circ\text{ kVA}$. On $500\text{ kVA}$ base: $\mathbf{Z}_B=3+j8\%=8.544\angle69.44^\circ\%$, $\mathbf{Z}_A+\mathbf{Z}_B=4+j13\%=13.601\angle72.90^\circ\%$: $$\mathbf{S}_A=750\angle36.87^\circ\left(\frac{8.544\angle69.44^\circ}{13.601\angle72.90^\circ}\right)^*=\boxed{471.1\angle40.32^\circ\text{ kVA}\ (0.762\text{ lag})}$$ $$\mathbf{S}_B=750\angle36.87^\circ\left(\frac{5.099\angle78.69^\circ}{13.601\angle72.90^\circ}\right)^*=\boxed{281.2\angle31.08^\circ\text{ kVA}\ (0.857\text{ lag})}$$

**7. Three-phase $\Delta$-$Y$ regulation** *(Theraja Ex. 33.5)* $2\text{ MVA}$, $33/6.6\text{ kV}$ $\Delta$-$Y$, $R_1=8.0\ \Omega/\text{ph}$, $R_2=0.08\ \Omega/\text{ph}$, $\%Z=7.0\%$, $0.75$ lag ($\sin\phi=0.6614$): $$V_{\text{ph2}}=6600/\sqrt{3}=3810.5\text{ V},\quad a_{\text{ph}}=33000/3810.5=8.6603,\quad I_{2,\text{ph}}=\frac{2\times10^6}{\sqrt{3}(6600)}=174.95\text{ A}$$ $$R_{e2}=0.08+8.0/8.6603^2=0.1867\ \Omega,\quad Z_{e2}=0.070(3810.5/174.95)=1.5246\ \Omega,\quad X_{e2}=1.5131\ \Omega$$ $$\Delta V_{\text{ph2}}=174.95[0.1867(0.75)+1.5131(0.6614)]=199.6\text{ V},\quad \text{VR}=\frac{199.6}{3810.5}\times100\%=\boxed{5.24\%}$$ $$V_{L2,\text{load}}=\sqrt{3}(3810.5-199.6)=\boxed{6254\text{ V}}$$

**8. Open-delta ($V$-$V$) derating** *(Theraja Ex. 33.13)*[^3] Three $20\text{ kVA}$ units ($\Delta$-$\Delta$) serving $40\text{ kVA}$; one unit removed: $$S_{\text{unit,}V\text{-}V}=40/\sqrt{3}=\boxed{23.09\text{ kVA}}\ (\boxed{115.5\%\text{ rated}},\ 15.5\%\text{ overload})$$ $$S_{V\text{-}V,\text{rated}}=\sqrt{3}(20)=\boxed{34.64\text{ kVA}}\ (\boxed{57.74\%}\text{ of }60\text{ kVA}),\quad \%\text{ increase}=\frac{23.09-40/3}{40/3}\times100\%=\boxed{73.2\%}$$

## 4. Traps

- **Flipping $a$ and $K$:** Using $K^2$ instead of $1/K^2$ flips impedances by $a^4$. HV impedance is always larger than LV.
- **Gross vs. net core area:** Multiply gross area by $k_s\approx0.90$ before solving $E=4.44fNB_mA_c$.
- **Unscaled SC loss:** $P_{sc}=P_{\text{cu,FL}}$ only when $I_{sc}=I_{\text{FL}}$; else scale by $(I_{\text{FL}}/I_{sc})^2$.
- **Mixing LV and HV test data:** Refer OC (LV) or SC (HV) through $a^2$ before combining.
- **Regulation sign:** Use $-$ for leading PF, not $+$. Zero/negative VR occurs only at leading PF.
- **$\eta_{\max}$ at full load:** Peak efficiency occurs at $x_{\max}=\sqrt{P_i/P_{\text{cu,FL}}}$, not $x=1$.
- **All-day efficiency errors:** Compute $x_k$ from kVA ($P_k/\text{PF}_k$), not kW, and run $P_i$ all $24\text{ h}$.
- **Unmatched parallel bases:** Convert $\%Z$ to one common kVA base before dividing load.
- **Line ratio in $\Delta$-$Y$ or $Y$-$\Delta$:** Convert to phase voltages first ($a_{\text{ph}}=5\sqrt{3}=8.660$ for $33/6.6\text{ kV}$ $\Delta$-$Y$).
- **Dividing $V$-$V$ load by 2:** Each unit carries $S_L/\sqrt{3}=0.5774S_L$, not $0.50S_L$.
- **Open-circuiting a CT secondary:** Causes core saturation and lethal voltage spikes; short the CT before disconnecting meters.

[^1]: Theraja Ch. 32, Ex. 32.61 (pp. 1170-1171) misprints $150\text{ kVA}$ as $250$ and inverts $\sqrt{1.6/1.4}$ ($160\text{ kVA}$, $98.2\%$). Exact: $140.31\text{ kVA}$, $98.04\%$.

[^2]: Theraja Ch. 32, Ex. 32.102 (p. 1199) rounds intermediates ($470$, $280\text{ kVA}$) with negative lagging angles. Exact IEEE $\mathbf{S}=P+jQ$: $471.1\text{ kVA}$ at $0.762$ lag, $281.2\text{ kVA}$ at $0.857$ lag.

[^3]: Theraja Ch. 33, Ex. 33.13(v) (p. 1225) labels $23.1/13.33=173.2\%$ as "percentage increase." The actual increase is $(23.09-13.33)/13.33=73.2\%$.
