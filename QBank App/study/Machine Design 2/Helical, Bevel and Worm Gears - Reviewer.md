---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Gears"
drill: md2-helical-bevel-worm
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - gears
  - helical-gears
  - bevel-gears
  - worm-gears
---

# Helical, Bevel and Worm Gears - Reviewer

> [!abstract] What this lesson asks for
> - Helical gear geometry ($\alpha$, $p_N$, $\phi_N$, $b_{\min}$), formative teeth, Lewis strength, wear load, end thrust, and crossed helical drives.
> - Bevel gear types (mitre, angular, crown, Zerol, hypoid), pitch angles, cone distance, blank dimensions, and Tredgold's formative teeth.
> - Bevel Lewis strength, wear load, mean-radius tooth forces, and overhung pinion shaft sizing.
> - Worm types, lead, lead angle, starts, velocity ratio, efficiency, self-locking, tooth forces, bronze wheel strength/wear, and thermal rating.

Full treatment, derivations, and every worked step: [[Helical, Bevel and Worm Gears]].

## 1. Terms

- **Helical gear:** Teeth wind around the pitch cylinder at constant helix angle $\alpha$ ($\psi$ in US practice). Parallel-shaft pairs keep line contact with gradual engagement for quieter high-speed drives, and mesh right-hand with left-hand at equal helix angles.
- **Double helical (herringbone) gear:** Opposite-hand helices cut back to back on one wheel so axial thrusts cancel internally, leaving zero net bearing thrust.
- **Crossed helical gears:** Connect non-parallel, non-intersecting shafts; point contact limits them to light loads.
- **Formative (virtual) teeth ($T_E$):** Tooth count of an equivalent spur gear matching a helical gear's normal section or a bevel gear's developed back cone (Tredgold's approximation).
- **Bevel gear types:**
  - **Mitre:** Equal bevel gears ($V.R.=1$, $\theta_{P1}=\theta_{P2}=45^\circ$) on $90^\circ$ shafts.
  - **Angular:** Intersecting shafts at any angle other than $90^\circ$.
  - **Crown:** Pitch angle $90^\circ$ (flat pitch cone; bevel equivalent of a rack).
  - **Zerol:** Curved teeth with zero spiral angle at mid-face; same thrust as straight bevels.
  - **Hypoid:** Curved teeth on non-intersecting, offset shafts with hyperboloid pitch surfaces (automotive axles).
- **Bevel cone terms:** **Cone centre** $O$ is the pitch-cone apex; **cone distance** $L$ is the slant height from $O$ to the large end; **face angle** is $\theta_P+\text{addendum angle}$; **root angle** is $\theta_P-\text{dedendum angle}$. Bevel gears are non-interchangeable and come in matched pairs.
- **Worm and worm gear (wheel):** Hardened steel screw driving a concave-face phosphor-bronze wheel on non-intersecting $90^\circ$ shafts (single-stage ratios up to $300:1$). Bronze-on-steel cuts sliding friction and prevents galling.
- **Worm terms:** **Axial pitch** $p_a$ equals wheel circular pitch $p_c=\pi m$; **lead** $l=p_a n$ ($n$ starts); **lead angle** $\lambda$ is measured from the normal plane, so worm helix angle $\alpha_W=90^\circ-\lambda$.
- **Self-locking worm:** Irreversible drive where the wheel cannot back-drive the worm; occurs whenever $\eta<50\%$ ($\lambda<\phi_1$).

>
> [!tip] Quick fact: standard ranges and proportions
> 

> - **Helical:** $\alpha=20^\circ$ to $35^\circ$ (single), up to $45^\circ$ (herringbone); $b_{\max}=12.5m$ to $20m$ (single), $20m$ to $30m$ (herringbone); AGMA $a=0.8m$, $d=1.0m$.
> - **Bevel (large end):** $a=1.0m$, $d=1.2m$, $c=0.2m$; $b=6.3m$ to $9.5m$ and $b\le L/3$.
> - **Worm:** practical $\lambda=9^\circ$ to $45^\circ$ (safe minimum $12.5^\circ$); $\phi=14.5^\circ$ (1 or 2 starts), $20^\circ$ (3 or 4 starts); oil rise $27$ to $38\ ^\circ\text{C}$, sump max $60\ ^\circ\text{C}$.

## 2. Formulas

Units unless noted: forces in $\text{N}$, lengths in $\text{mm}$, torque/moments in $\text{N}\cdot\text{mm}$, stresses and $K$ in $\text{MPa}$ ($\text{N/mm}^2$), $v$ in $\text{m/s}$.

### Helical gears

![[15.13-01-helical-gear-nomenclature.webp|420]]
*Helical gear nomenclature: helix angle $\alpha$, transverse circular pitch $p_c$, and normal pitch $p_N$. Khurmi Fig. 29.1, p. 1067.*

![[15.13-02-helical-face-width.webp|420]]
*Helical face width, overlap advance, and resolution of $W_N$ into $W_T$ and axial thrust $W_A$. Khurmi Fig. 29.2, p. 1067.*

$$p_c=\pi m, \qquad p_N=p_c\cos\alpha, \qquad \tan\phi_N=\tan\phi\cos\alpha, \qquad P_a=\frac{p_c}{\tan\alpha}$$

$$T_E=\frac{T}{\cos^3\alpha}, \qquad W_A=W_T\tan\alpha, \qquad b_{\min}=\frac{1.15\pi m}{\tan\alpha}\ \left(\text{herringbone: }\frac{2.3\pi m}{\tan\alpha}\right)$$

$$W_T=(\sigma_o C_v)b\pi m y', \qquad W_S=\sigma_e b\pi m y', \qquad W_w=\frac{D_P b Q K}{\cos^2\alpha}$$

- $C_v$: $\frac{6}{6+v}$ ($5$ to $10\ \text{m/s}$); $\frac{15}{15+v}$ ($10$ to $20\ \text{m/s}$); $\frac{0.75}{0.75+\sqrt{v}}$ ($v>20\ \text{m/s}$).
- $Q=\frac{2V.R.}{V.R.+1}$, $K=\frac{\sigma_{es}^2\sin\phi_N}{1.4}\left(\frac{1}{E_P}+\frac{1}{E_G}\right)$.
- **Crossed helical ($90^\circ$):** same hand $\Sigma=\psi_1+\psi_2$, opposite $\Sigma=|\psi_1-\psi_2|$; $m_w=\frac{D_2\tan\psi_1}{D_1}$; $e=\frac{\cos\phi_n-f\cot\psi_1}{\cos\phi_n+f\tan\psi_1}$.
- **US-unit forms:** $P_{dn}=P_d/\cos\psi$, $F_s=\frac{\sigma b Y}{K_f P_{dn}}$, $F_w=\frac{b D_p Q K_g}{\cos^2\psi}$.

### Bevel gears

![[15.13-04-bevel-terms.webp|420]]
*Bevel pitch cone, cone centre $O$, cone distance $L$, back cone, and mounting dimensions. Khurmi Fig. 30.3, p. 1082.*

![[15.13-06-bevel-forces.webp|420]]
*Bevel pinion tooth forces $W_T$, axial thrust $W_{RH}$, and radial load $W_{RV}$ at mean radius $R_m$. Khurmi Fig. 30.5, p. 1088.*

$$\tan\theta_{P1}=\frac{\sin\theta_S}{V.R.+\cos\theta_S} \quad \left(\text{at }90^\circ:\ \tan\theta_{P1}=\frac{T_P}{T_G}=\frac{1}{V.R.},\ \theta_{P2}=90^\circ-\theta_{P1}\right)$$

$$L=\frac{D_P}{2\sin\theta_{P1}}, \qquad D_O=D_P+2a\cos\theta_P, \qquad T_E=T\sec\theta_P=\frac{T}{\cos\theta_P}$$

$$W_T=(\sigma_o C_v)b\pi m y'\left(\frac{L-b}{L}\right), \qquad W_w=\frac{D_P b Q K}{\cos\theta_{P1}}, \qquad Q=\frac{2T_{EG}}{T_{EG}+T_{EP}}$$

$$R_m=\frac{D_P}{2}\left(\frac{L-b/2}{L}\right), \qquad W_T=\frac{T}{R_m}, \qquad W_{RH}=W_T\tan\phi\sin\theta_{P1}, \qquad W_{RV}=W_T\tan\phi\cos\theta_{P1}$$

- $C_v=\frac{3}{3+v}$ (form-cut) or $\frac{6}{6+v}$ (generated); $y'$ evaluated at $T_E$.
- Overhung pinion shaft: $M_1=W_{RV}(\text{overhang})-W_{RH}R_m$, $M_2=W_T(\text{overhang})$, $M=\sqrt{M_1^2+M_2^2}$, $T_e=\sqrt{M^2+T^2}=\frac{\pi}{16}\tau d^3$.

### Worm gears

![[15.13-10-lead-triangle.webp|420]]
*Developed worm thread turn: base $\pi D_W$, height $l=p_a n$, and lead angle $\lambda$. Khurmi Fig. 31.4, p. 1104.*

![[15.13-11-worm-forces.webp|420]]
*Orthogonal worm tooth forces: tangential $W_T$, axial thrust $W_A$, and radial separating force $W_R$. Khurmi Fig. 31.5, p. 1111.*

$$l=p_a n, \qquad \tan\lambda=\frac{l}{\pi D_W}=\frac{mn}{D_W}, \qquad V.R.=\frac{N_W}{N_G}=\frac{T_G}{n}, \qquad x=\frac{D_W+D_G}{2}$$

$$\eta=\frac{\tan\lambda(\cos\phi-\mu\tan\lambda)}{\cos\phi\tan\lambda+\mu}, \qquad \text{square-thread: }\eta=\frac{\tan\lambda}{\tan(\lambda+\phi_1)}$$

$$v_r=\frac{\pi D_W N_W}{\cos\lambda}\ (\text{m/min},\ D_W\text{ in m}), \qquad W_T=\frac{2T_W}{D_W}, \qquad W_A=\frac{W_T}{\tan\lambda}, \qquad W_R=W_A\tan\phi$$

$$W_{T,\text{wheel}}=(\sigma_o C_v)b\pi m y, \qquad W_D=\frac{W_T}{C_v}, \qquad W_S=\sigma_e b\pi m y, \qquad W_w=D_G b K$$

$$Q_g=P(1-\eta), \qquad Q_d=A\Delta t(378), \qquad P_{\text{AGMA}}=\frac{3650x^{1.7}}{V.R.+5}\ (\text{kW},\ x\text{ in m}), \qquad V.R.=\cot^3\lambda$$

- Khurmi SI friction: $\mu=0.275/v_r^{0.25}$ ($12$ to $180\ \text{m/min}$); $\mu=0.025+v_r/18,000$ ($>180\ \text{m/min}$). US bronze: $f=0.155/v_r^{0.2}$ ($3$ to $70\ \text{fpm}$); $f=0.32/v_r^{0.36}$ ($70$ to $3000\ \text{fpm}$).
- $C_v=\frac{6}{6+v}$; $A=\frac{\pi}{4}(D_W^2+D_G^2)$ in $\text{m}^2$; Table 31.5 $K$ ($\lambda\le 10^\circ$): $0.550\ \text{N/mm}^2$ (hardened steel on phosphor bronze), $0.345$ (on cast iron). Raise $K$ by $25\%$ ($10^\circ$ to $25^\circ$) and $50\%$ ($>25^\circ$).

## 3. Worked answers

### 1. High-speed helical pair: module, face width, and wear (Khurmi Ex. 29.1)

Given: $P=15\ \text{kW}$, $N_P=10,000\ \text{rpm}$, $D_P=80\ \text{mm}$, $D_G=320\ \text{mm}$, $20^\circ$ stub, $\alpha=45^\circ$, $\sigma_o=100\ \text{MPa}$, $\sigma_{es}=618\ \text{MPa}$, $E=200\ \text{GPa}$, $b=12.5m$. Pinion governs. $$T=\frac{15,000\times 60}{2\pi(10,000)}=14.324\ \text{N}\cdot\text{m}, \qquad W_T=\frac{2(14,324)}{80}=358.1\ \text{N}$$ $$v=\frac{\pi(0.08)(10,000)}{60}=41.89\ \text{m/s}, \qquad C_v=\frac{0.75}{0.75+\sqrt{41.89}}=0.1038$$ $$T_E=\frac{80/m}{\cos^3 45^\circ}=\frac{226.27}{m}, \qquad y'=0.175-\frac{0.841}{T_E}=0.175-0.00372m$$ $$358.1=(100)(0.1038)(12.5m)\pi m(0.175-0.00372m) \implies m=2.30\ \text{mm} \rightarrow \boxed{m=2.5\ \text{mm}}$$ $$b=12.5(2.5)=31.25\ \text{mm} \rightarrow \boxed{b=32\ \text{mm}}$$ $$V.R.=4, \quad Q=\frac{2(4)}{5}=1.6, \quad \phi_N=\tan^{-1}(\tan 20^\circ\cos 45^\circ)=14.43^\circ$$ $$K=\frac{618^2\sin 14.43^\circ}{1.4}\left(\frac{2}{200,000}\right)=0.680\ \text{N/mm}^2, \quad W_w=\frac{80(32)(1.6)(0.680)}{\cos^2 45^\circ}=\boxed{5570\ \text{N}\gg 358.1\ \text{N}\ (\text{safe})}$$[^1]

### 2. Helical module, face width from normal pitch, and end thrust (Khurmi Ex. 29.2)

Given: $P=35\ \text{kW}$, $N=1500\ \text{rpm}$, $T_G=24$, $\alpha=30^\circ$, $20^\circ$ full-depth, $\sigma_o=56\ \text{MPa}$, $b=3p_N$, $C_v=15/(15+v)$. $$T=\frac{35,000\times 60}{2\pi(1500)}=222.8\ \text{N}\cdot\text{m}, \quad T_E=\frac{24}{\cos^3 30^\circ}=36.95, \quad y'=0.154-\frac{0.912}{36.95}=0.1293$$ $$W_T=\frac{2(222,817)}{24m}=\frac{18,568}{m}\ \text{N}, \quad v=1.885m\ \text{m/s}, \quad b=3\pi m\cos 30^\circ=8.162m$$ $$\frac{18,568}{m}=56\left(\frac{15}{15+1.885m}\right)(8.162m)\pi m(0.1293) \implies m=5.54\ \text{mm} \rightarrow \boxed{m=6\ \text{mm}}$$ $$D_G=6(24)=\boxed{144\ \text{mm}}, \quad b=8.162(6)=48.97\ \text{mm}\rightarrow\boxed{b=50\ \text{mm}}$$ $$W_T=\frac{18,568}{6}=3095\ \text{N}, \qquad W_A=3095\tan 30^\circ=\boxed{1787\ \text{N}}$$[^2]

### 3. Bevel pinion module and blank dimensions (Khurmi Ex. 30.1)

Given: $35\ \text{kW}$, $N_P=1200\ \text{rpm}$, $N_G=780\ \text{rpm}$, $90^\circ$ shafts, $T_P=30$, $14.5^\circ$ involute, $\sigma_w=140\frac{280}{280+v}\ \text{MPa}$ ($v$ in $\text{m/min}$), $y'=0.124-0.686/T_E$, $b=L/4$. $$V.R.=\frac{1200}{780}=1.5385, \quad T_G=46, \quad \theta_{P1}=\tan^{-1}\left(\frac{1}{1.5385}\right)=33.02^\circ, \quad \theta_{P2}=56.98^\circ$$ $$T_{EP}=30\sec 33.02^\circ=35.78 \implies y'_P=0.1048\ (\text{governs vs. }y'_G=0.1159)$$ $$T=278.5\ \text{N}\cdot\text{m}, \quad W_T=\frac{18,568}{m}\ \text{N}, \quad L=\frac{30m}{2\sin 33.02^\circ}=27.52m, \quad b=6.881m$$ $$\frac{18,568}{m}=140\left(\frac{280}{280+113.1m}\right)(6.881m)\pi m(0.1048)(0.75) \implies m=6.59\ \text{mm} \rightarrow \boxed{m=8\ \text{mm}}$$ $$L=\boxed{220.2\ \text{mm}}, \quad b=\boxed{55.1\ \text{mm}}, \quad a=\boxed{8\ \text{mm}}, \quad d=\boxed{9.6\ \text{mm}}, \quad D_O=240+2(8)\cos 33.02^\circ=\boxed{253.4\ \text{mm}}$$

### 4. Bevel gear forces and pinion shaft diameter (Khurmi Ex. 30.4)

Given: $37.5\ \text{kW}$, $N_P=750\ \text{rpm}$, $V.R.=3$, $90^\circ$ shafts, $T_P=20$, $20^\circ$ full-depth, $\sigma_{oP}=100\ \text{MPa}$, $\sigma_{oG}=70\ \text{MPa}$, $b=L/3$, $C_v=3/(3+v)$, overhang $150\ \text{mm}$, shaft $\tau=45\ \text{MPa}$. $$\theta_{P1}=\tan^{-1}(1/3)=18.43^\circ, \quad T_{EP}=21.08\ (y'*P=0.1107), \quad T*{EG}=189.74\ (y'*G=0.1492)$$ $$\sigma*{oP}y'*P=11.07, \quad \sigma*{oG}y'*G=10.44 \implies \text{gear governs; Lewis gives }m=8.82\ \text{mm}\rightarrow\boxed{m=10\ \text{mm}}$$ $$D_P=200\ \text{mm}, \quad L=316.2\ \text{mm}, \quad b=105.4\ \text{mm}, \quad R_m=100\left(\frac{316.2-52.7}{316.2}\right)=83.33\ \text{mm}$$ $$T_P=477.5\ \text{N}\cdot\text{m}, \quad W_T=\frac{477,465}{83.33}=5730\ \text{N}, \quad W*{RH}=659.5\ \text{N}, \quad W_{RV}=1978\ \text{N}$$ $$M_1=1978(150)-659.5(83.33)=241,802\ \text{N}\cdot\text{mm}, \quad M_2=5730(150)=859,437\ \text{N}\cdot\text{mm}$$ $$M=892,804\ \text{N}\cdot\text{mm}, \quad T_e=\sqrt{M^2+T_P^2}=1.012\times 10^6\ \text{N}\cdot\text{mm}$$ $$d_P=\left(\frac{16\times 1.012\times 10^6}{\pi(45)}\right)^{1/3}=48.57\ \text{mm}\rightarrow\boxed{d_P=50\ \text{mm}}$$[^3]

### 5. Worm tooth forces and efficiency (Khurmi Ex. 31.2)

Given: $15\ \text{kW}$, $N_W=2000\ \text{rpm}$, $n=3$, $D_W=65\ \text{mm}$, $T_G=90$, $m=6\ \text{mm}$, $\phi=20^\circ$, $\mu=0.10$. $$T_W=\frac{15,000\times 60}{2\pi(2000)}=71.62\ \text{N}\cdot\text{m}, \qquad W_T=\frac{2(71,620)}{65}=\boxed{2204\ \text{N}}$$ $$\tan\lambda=\frac{6(3)}{65}=0.2769\ (\lambda=15.48^\circ), \qquad W_A=\frac{2204}{0.2769}=\boxed{7958\ \text{N}}, \qquad W_R=7958\tan 20^\circ=\boxed{2896\ \text{N}}$$ $$\eta=\frac{0.2769(\cos 20^\circ-0.10\times 0.2769)}{\cos 20^\circ(0.2769)+0.10}=\boxed{70.1\%}$$[^4]

## 4. Traps

- **Formative-teeth exponent:** Helical uses $T/\cos^3\alpha$ (cube); bevel uses $T/\cos\theta_P$ (first power).
- **Hob vs. shaper plane:** A standard hob sets module and pressure angle in the **normal plane**; a Fellows shaper sets them in the **transverse plane**.
- **Axial pitch convention split:** Khurmi labels transverse circular pitch $p_c$ as "axial pitch" in Ch. 29, while Llovido and AGMA define axial pitch as $P_a=p_c/\tan\psi$. Both yield the same $b_{\min}=1.15\pi m/\tan\alpha$.
- **Weaker wheel check:** Compare $\sigma_o y'$ for pinion and gear when materials differ; the smaller product governs.
- **Bevel force location and sign:** Apply forces at the **mean radius** $R_m$, never the large end. In overhung bending, $W_{RH}R_m$ **subtracts** from $W_{RV}(\text{overhang})$.
- **Force swaps at $90^\circ$:** On bevels, pinion axial thrust equals gear radial load (and vice versa). On worms, worm axial thrust equals wheel tangential force, and worm tangential force equals wheel axial thrust.
- **Bevel angles and types:** Face angle adds addendum ($\theta_P+\alpha$); root angle subtracts dedendum ($\theta_P-\beta$). Zerol bevels use intersecting shafts; hypoid gears use **offset, non-intersecting** shafts.
- **Worm lead, ratio, and thermal units:** Lead is $l=p_a n$ (not $p_a$); $V.R.=T_G/n$ (never $D_G/D_W$); worm helix angle is $90^\circ-\lambda$. Raise Table 31.5 $K$ by $25\%$ ($10^\circ$ to $25^\circ$) or $50\%$ ($>25^\circ$). Enter $x$ in **metres** in $P_{\text{AGMA}}$; $A$ includes both worm and wheel projected areas in $\text{m}^2$.

[^1]: Khurmi Ex. 29.1 prints $W_w=5554\ \text{N}$ using rounded $\phi_N=14.4^\circ$ and $K=0.678\ \text{N/mm}^2$.

[^2]: Khurmi Ex. 29.2 prints $W_A=1790\ \text{N}$ using rounded $T=223\ \text{N}\cdot\text{m}$ and $\tan 30^\circ=0.577$.

[^3]: Khurmi Ex. 30.4 prints $W_T=5731\ \text{N}$, $W_{RH}=659\ \text{N}$, $W_{RV}=1979\ \text{N}$ using rounded $R_m=83.3\ \text{mm}$.

[^4]: Khurmi Ex. 31.2 prints $W_T=2203\ \text{N}$, $W_A=7953\ \text{N}$, $W_R=2895\ \text{N}$ using rounded $T_W=71.6\ \text{N}\cdot\text{m}$ and $\tan\lambda=0.277$.
