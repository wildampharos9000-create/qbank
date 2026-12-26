---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Heat, kinetic theory & thermodynamics (physics level)"
drill: phys-heat-kinetic-theory-and
board-subject: MESL
tags:
  - physics-for-engineers
  - thermodynamics
  - heat-transfer
  - kinetic-theory
  - reviewer
---

# Heat, Kinetic Theory, and Thermodynamics (Physics Level) - Reviewer

> [!abstract] What this lesson asks for
> - Temperature scales, intervals, gauge vs. absolute pressure, thermal expansion, and thermal stress.
> - Sensible and latent heat, calorimetry with phase-change checks, and water's triple and critical points.
> - Conduction in series walls, Newton's law of cooling, and Stefan-Boltzmann radiation.
> - Ideal gas laws, kinetic pressure, molecular speeds, equipartition, and mean free path.
> - First, Second, and Third Laws, ideal-gas processes, Carnot limits, and entropy changes.

Full treatment, derivations, and every worked step: [[Heat, Kinetic Theory, and Thermodynamics (Physics Level)]].

## 1. Terms

- **Zeroth Law:** If bodies $A$ and $B$ are each in thermal equilibrium with body $C$, then $A$ and $B$ are in thermal equilibrium with each other.
- **Absolute zero:** Lower thermodynamic limit ($0\text{ K}$, $-273.15^\circ\text{C}$, $-459.67^\circ\text{F}$, $0^\circ\text{R}$) where classical translational motion stops.
- **Absolute vs. gauge pressure:** $P_{\text{abs}}$ starts at vacuum ($0\text{ kPa abs}$); $P_{\text{gauge}}$ is measured from local $P_{\text{atm}}$ ($101.325\text{ kPa}$ at sea level); $P_{\text{vac}} = P_{\text{atm}} - P_{\text{abs}}$.
- **Anomalous water expansion:** Liquid water contracts from $0^\circ\text{C}$ to $4^\circ\text{C}$ and peaks in density ($1000\text{ kg/m}^3$) at $4^\circ\text{C}$; its fusion curve has negative slope ($dP/dT < 0$).
- **Bimetallic strip:** Bonded metals ($\alpha_1 > \alpha_2$) bending toward the lower-$\alpha$ metal when heated and toward the higher-$\alpha$ metal when cooled.
- **Heat ($Q$) vs. internal energy ($U$):** Heat crosses a boundary due to a temperature difference. Internal energy is stored microscopic kinetic and potential energy.
- **Sensible vs. latent heat:** Sensible heat changes temperature at constant phase; latent heat changes phase at constant $T$ and $P$ ($+$ melting/boiling, $-$ freezing/condensing).
- **Triple and critical points (water):** Triple point ($0.01^\circ\text{C}$, $0.6113\text{ kPa}$): ice, liquid, and vapor coexist. Critical point ($373.95^\circ\text{C}$, $22.064\text{ MPa}$): liquid-vapor distinction vanishes.
- **Heat transfer modes:** Conduction (molecular/electron contact, no bulk flow), convection (surface plus moving fluid), and radiation (electromagnetic waves, no medium).
- **Blackbody and emissivity ($\varepsilon$):** Ideal emitter/absorber has $\varepsilon=1$; gray surfaces have $0<\varepsilon\le 1$.
- **Ideal gas and mean free path ($\lambda$):** Point molecules with elastic collisions and negligible forces; $\lambda$ is the average distance between collisions.
- **Equipartition:** Each active degree of freedom ($f$) holds $\frac{1}{2}k_BT$ per molecule: monatomic $f=3$, diatomic ($300\text{ K}$) $f=5$, nonlinear polyatomic $f=6$.
- **Systems:** Closed (fixed mass), open (control volume with flow), isolated (no mass or energy exchange).
- **Laws of thermodynamics:** First Law conserves energy ($\Delta U=Q-W$). Second Law limits engine efficiency (Kelvin-Planck) and forbids unassisted cold-to-hot heat flow (Clausius). Third Law sets entropy of a pure crystal to zero as $T\to 0\text{ K}$.
- **Enthalpy ($H$) and entropy ($S$):** $H=U+PV$ equals $Q_P$ for reversible isobaric heating without shaft work. $S$ measures disorder; $\Delta S_{\text{univ}}\ge 0$.

## 2. Formulas

Constants: $P_{\text{atm}}=101.325\text{ kPa}$, $c_w=4.187$, $c_{\text{ice}}=2.094\text{ kJ/(kg}\cdot\text{K)}$, $L_f=335$, $L_v=2257\text{ kJ/kg}$, $\sigma=5.67\times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$, $R_u=8.314\text{ kJ/(kmol}\cdot\text{K)}$, $k_B=1.3806\times 10^{-23}\text{ J/K}$, $R_{\text{air}}=0.287\text{ kJ/(kg}\cdot\text{K)}$.

### Expansion and thermal stress

![[phys1-8-01-thermal-expansion-stress.png|420]]
*Thermal expansion of plates with holes and liquid overflow (left), and thermal stress with bimetallic bending (right).*

$$t_{\text{F}}=\frac{9}{5}t_{\text{C}}+32, \quad T_{\text{K}}=t_{\text{C}}+273.15, \quad T_{\text{R}}=t_{\text{F}}+459.67, \quad \Delta T_{\text{K}}=\Delta t_{\text{C}}=\frac{5}{9}\Delta t_{\text{F}}$$ $$P_{\text{abs}}=P_{\text{atm}}+P_{\text{gauge}}=P_{\text{atm}}-P_{\text{vac}}, \quad \Delta L=\alpha L_0\Delta T, \quad \Delta A=2\alpha A_0\Delta T, \quad \Delta V=3\alpha V_0\Delta T$$ $$\Delta V_{\text{app}}=(\beta_{\text{liq}}-3\alpha_{\text{vessel}})V_0\Delta T, \quad \sigma=E\left(\alpha\Delta T-\frac{\delta_{\text{gap}}}{L_0}\right), \quad F=\sigma A$$

Symbols: $\alpha,\beta$ ($1/^\circ\text{C}$), $E$ ($\text{Pa}$), $\delta_{\text{gap}}$ ($\text{m}$). Holes expand outward like solid material.

### Calorimetry and phase changes

![[phys1-8-02-heating-curve-phase-diagram.png|420]]
*Heating curve of $1\text{ kg}$ water at $1\text{ atm}$ (left) and $P\text{-}T$ phase diagram with negative fusion slope (right).*

$$Q_s=mc\Delta T, \quad Q_L=\pm mL, \quad \sum Q_i=0 \quad (Q_{\text{gained}}=Q_{\text{lost}})$$

### Heat transfer

![[phys1-8-03-heat-transfer-resistance.png|420]]
*Composite wall series thermal resistance circuit (left) and convection vs. $T^4$ radiation flux (right).*

$$\dot{Q}_{\text{cond}}=\frac{kA\Delta T}{L}=\frac{\Delta T}{R_{\text{cond}}}, \quad R_{\text{cond}}=\frac{L}{kA}, \quad \dot{Q}_{\text{conv}}=hA(T_s-T_\infty), \quad R_{\text{conv}}=\frac{1}{hA}$$ $$\dot{Q}=\frac{\Delta T}{R_{\text{tot}}}=UA\Delta T, \quad P_{\text{net}}=\varepsilon\sigma A(T^4-T_{\text{surr}}^4)$$

Symbols: $k$ ($\text{W/(m}\cdot\text{K)}$), $h,U$ ($\text{W/(m}^2\cdot\text{K)}$), $R$ ($\text{K/W}$), $T$ ($\text{K}$ or $^\circ\text{R}$). Note: $1\text{ Btu/(h}\cdot\text{ft}\cdot{}^\circ\text{F)}=1.7307\text{ W/(m}\cdot\text{K)}$.

### Ideal gases and kinetic theory

![[phys1-8-04-maxwell-boltzmann-dof.png|420]]
*Maxwell-Boltzmann speed distribution for $\text{N}_2$ at $300\text{ K}$ and $900\text{ K}$ (left) and equipartition heat capacities (right).*

$$PV=nR_uT=Nk_BT=mRT, \quad R=\frac{R_u}{M}, \quad P_{\text{tot}}=\sum P_i, \quad P=\frac{1}{3}\rho v_{\text{rms}}^2, \quad K_{\text{avg}}=\frac{3}{2}k_BT$$ $$v_{\text{mp}}=\sqrt{\frac{2R_uT}{M}}, \quad v_{\text{avg}}=\sqrt{\frac{8R_uT}{\pi M}}, \quad v_{\text{rms}}=\sqrt{\frac{3R_uT}{M}}, \quad \lambda=\frac{k_BT}{\sqrt{2}\pi d^2P}$$ $$C_v=\frac{f}{2}R_u, \quad C_p=C_v+R_u, \quad c_p-c_v=R, \quad k=\gamma=\frac{c_p}{c_v}$$

Symbols: $M$ ($\text{kg/mol}$ for $v$ in $\text{m/s}$ with $R_u=8.314\text{ J/(mol}\cdot\text{K)}$), $d$ ($\text{m}$), $P$ ($\text{Pa}$). Ratio $v_{\text{mp}}:v_{\text{avg}}:v_{\text{rms}}=1:1.128:1.225$.

### Laws, cycles, and entropy

![[phys1-8-05-pv-processes-carnot.png|420]]
*Ideal-gas processes on the $P\text{-}V$ plane (left) and Carnot $T\text{-}S$ rectangle with engine and COP limits (right).*

$$\Delta U=Q-W, \quad W=\int P,dV \text{ (closed)}, \quad W_s=-\int V,dP \text{ (open)}$$

- Isochoric ($V=C$): $W=0$, $Q=\Delta U=mc_v\Delta T$.
- Isobaric ($P=C$): $W=P(V_2-V_1)$, $Q=\Delta H=mc_p\Delta T$.
- Isothermal ($T=C$): $\Delta U=0$, $Q=W=P_1V_1\ln(V_2/V_1)$.
- Adiabatic ($Q=0$, rev.): $PV^k=C$, $TV^{k-1}=C$, $W=(P_1V_1-P_2V_2)/(k-1)=-\Delta U$.

$$\eta=\frac{W_{\text{net}}}{Q_H}=1-\frac{Q_C}{Q_H}, \quad \eta_C=1-\frac{T_C}{T_H}, \quad \text{COP}_R=\frac{Q_C}{W_{\text{in}}}, \quad \text{COP}_{HP}=\text{COP}R+1$$ $$\Delta S{\text{phase}}=\pm\frac{mL}{T}, \quad \Delta S_{\text{liq}}=mc\ln\frac{T_2}{T_1}, \quad \Delta S_{\text{gas}}=mc_p\ln\frac{T_2}{T_1}-mR\ln\frac{P_2}{P_1}$$

## 3. Worked answers

**1. Hole expansion and overflow.** Brass hole ($\alpha=19.0\times 10^{-6}/^\circ\text{C}$, $D_0=40.000\text{ mm}$, $\Delta T=160.0^\circ\text{C}$); $500\text{ cm}^3$ Pyrex ($\alpha_g=3.2\times 10^{-6}/^\circ\text{C}$) with Hg ($\beta=1.82\times 10^{-4}/^\circ\text{C}$, $\Delta T=75.0^\circ\text{C}$). $$\Delta D=(19.0\times 10^{-6})(40.000\text{ mm})(160.0)=0.1216\text{ mm}\implies\boxed{D_f=40.1216\text{ mm}}$$ $$\Delta A=2(19.0\times 10^{-6})(1256.64\text{ mm}^2)(160.0)=\boxed{7.640\text{ mm}^2}$$ $$\Delta V_{\text{app}}=(1.82\times 10^{-4}-9.60\times 10^{-6})(500\text{ cm}^3)(75.0)=\boxed{6.47\text{ cm}^3}$$

**2. Steel rail thermal stress.** $L_0=12.0\text{ m}$, $A=6.0\times 10^{-3}\text{ m}^2$, $E=207\text{ GPa}$, $\alpha=11.7\times 10^{-6}/^\circ\text{C}$, $\Delta T=30.0^\circ\text{C}$, $\delta=2.0\text{ mm}$. $$\Delta L_{\text{free}}=(11.7\times 10^{-6})(12.0\text{ m})(30.0)=4.212\text{ mm}$$ $$\sigma_{\text{full}}=(207\times 10^9\text{ Pa})(11.7\times 10^{-6})(30.0)=\boxed{72.66\text{ MPa (comp.)}}$$ $$\sigma_{\text{gap}}=(207\times 10^9)\frac{4.212-2.000}{12000}=\boxed{38.16\text{ MPa}}, \quad F_{\text{gap}}=\sigma_{\text{gap}}A=\boxed{228.9\text{ kN}}$$

**3. Partial melting calorimetry.** $0.250\text{ kg}$ Al ($c=0.900$) and $0.600\text{ kg}$ water at $25.0^\circ\text{C}$; $0.220\text{ kg}$ ice at $-15.0^\circ\text{C}$. $$Q_{\text{warm}}=(0.220)(2.094)(15.0)=6.910\text{ kJ}, \quad Q_{\text{need}}=6.910+(0.220)(335)=80.610\text{ kJ}$$ $$Q_{\text{avail}}=[(0.600)(4.187)+(0.250)(0.900)](http://25.0)=68.430\text{ kJ}$$ $$m_{\text{melted}}=\frac{68.430-6.910}{335}=0.1836\text{ kg}\implies\boxed{T_f=0.0^\circ\text{C},\ m_{\text{ice}}=0.0364\text{ kg},\ m_{\text{liq}}=0.784\text{ kg}}$$

**4. Steam pipe heat loss.** $D=0.100\text{ m}$, $L=4.0\text{ m}$, $T_s=180^\circ\text{C}$ ($453.15\text{ K}$), $T_{\text{surr}}=25^\circ\text{C}$ ($298.15\text{ K}$), $h=12.0$, $\varepsilon=0.80$. $$A=\pi(0.100\text{ m})(4.0\text{ m})=1.2566\text{ m}^2$$ $$\dot{Q}_{\text{conv}}=(12.0)(1.2566)(155)=\boxed{2.34\text{ kW}}$$ $$\dot{Q}_{\text{rad}}=(0.80)(5.67\times 10^{-8})(1.2566)(453.15^4-298.15^4)=\boxed{1.95\text{ kW}}$$ $$\dot{Q}_{\text{tot}}=2.337+1.953=\boxed{4.29\text{ kW}}$$

**5. Gas mixture and $\text{N}_2$ speeds.** $V=0.500\text{ m}^3$, $T=300.15\text{ K}$, $1.20\text{ kg}$ $\text{O}_2$ ($M=32$), $1.40\text{ kg}$ $\text{N}2$ ($M=28$), $d=3.70\times 10^{-10}\text{ m}$. $$P{\text{tot}}=\frac{(1.20/32+1.40/28)(8.314)(300.15)}{0.500}=\boxed{436.7\text{ kPa}}$$ $$v_{\text{rms}}=\sqrt{\frac{3(8.314)(300.15)}{0.028}}=\boxed{517.1\text{ m/s}}, \quad K_{\text{avg}}=1.5(1.3806\times 10^{-23})(300.15)=\boxed{6.22\times 10^{-21}\text{ J}}$$ $$\lambda=\frac{(1.3806\times 10^{-23})(300.15)}{\sqrt{2}\pi(3.70\times 10^{-10})^2(436703\text{ Pa})}=\boxed{15.6\text{ nm}}$$

**6. Coupled Carnot cycles.** Engine: $Q_H=1200\text{ kJ}$, $527\to 27^\circ\text{C}$; refrigerator: $-13\to 27^\circ\text{C}$. $$\eta_C=1-\frac{300.15}{800.15}=\boxed{62.49\%}, \quad W_{\text{eng}}=(0.62488)(1200)=\boxed{749.9\text{ kJ}}$$ $$\text{COP}_R=\frac{260.15}{300.15-260.15}=\boxed{6.504}, \quad Q_{L,r}=(6.50375)(749.86)=\boxed{4877\text{ kJ}}$$

**7. Ideal-gas entropy.** $1.5\text{ kg}$ air ($c_p=1.005$, $R=0.287$), $100\text{ kPa},300\text{ K}\to 400\text{ kPa},450\text{ K}$. $$\Delta S=1.5\left[1.005\ln\frac{450}{300}-0.287\ln\frac{400}{100}\right]=\boxed{+0.0144\text{ kJ/K}}$$

## 4. Traps

1. **Relative temperatures:** Convert $^\circ\text{C}$ and $^\circ\text{F}$ to $\text{K}$ or $^\circ\text{R}$ before using $PV=mRT$, radiation $T^4$, or Carnot efficiency.
2. **Offsets on intervals:** Never add $32$ or $273$ to $\Delta T$; use $\Delta T_{\text{F}}=\frac{9}{5}\Delta T_{\text{C}}$ and $\Delta T_{\text{K}}=\Delta T_{\text{C}}$.
3. **Hole expansion:** Holes in isotropic solids expand outward when heated ($\Delta D=\alpha D_0\Delta T$).
4. **Assuming all ice melts:** Compare $Q_{\text{avail}}$ to $0^\circ\text{C}$ against $Q_{\text{warm}}+m_{\text{ice}}L_f$ before solving for $T_f>0^\circ\text{C}$.
5. **Radiation power:** Use $T_s^4-T_{\text{surr}}^4$, never $(T_s-T_{\text{surr}})^4$.
6. **Molar mass units in $v_{\text{rms}}$:** With $R_u=8.314\text{ J/(mol}\cdot\text{K)}$, use $M$ in $\text{kg/mol}$ ($0.028$ for $\text{N}_2$, not $28$).
7. **Incomplete $\Delta S$:** Include $-mR\ln(P_2/P_1)$ whenever both $T$ and $P$ change (Capote p. 416 omits it).
8. **Source misprints:** Capote p. 413 prints $R_{\text{O}_2}=0.268\text{ J/(kg}\cdot\text{K)}$ (true: $0.2598\text{ kJ/(kg}\cdot\text{K)}$) and missing `lb` in `lbmol`; p. 416 inverts Avogadro's ratio to $R_1/R_2=M_1/M_2$ (true: $M_2/M_1$). `ES Constants` p. 32 mislabels steel $\alpha$ as thermal conductivity, and p. 21 gives water's critical temperature as $375^\circ\text{C}$ (IAPWS-IF97: $373.95^\circ\text{C}$).
9. **Work sign split:** Physics/ME use $\Delta U=Q-W$ (expansion positive); IUPAC uses $\Delta E=q+w$ (compression positive).
10. **Perfect vacuum:** $-101.325\text{ kPag}$ (gauge) equals $0\text{ kPa abs}$ (absolute).
