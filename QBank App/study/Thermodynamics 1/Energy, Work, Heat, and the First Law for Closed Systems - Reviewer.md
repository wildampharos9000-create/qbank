---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "First law & energy analysis"
drill: thermo1-energy-work-heat-and-the-first-law
board-subject: PIPE
tags:
  - thermodynamics-1
  - reviewer
  - first-law
  - closed-systems
---

# Energy, Work, Heat, and the First Law for Closed Systems - Reviewer

> [!abstract] What this lesson asks for
> - Classify total energy into macroscopic ($\text{KE}, \text{PE}$), microscopic ($U$), mechanical ($e_{\text{mech}}$), and enthalpy ($H = U + PV$).
> - Distinguish heat from work by boundary choice, apply $Q - W = \Delta E$, and separate point functions from path functions.
> - Compute electrical, shaft, spring, surface tension, raising, and acceleration work, plus device and combined efficiencies.
> - Evaluate moving-boundary ($P,dV$) work across constant-volume, constant-pressure, isothermal, polytropic, spring, and piston-on-stops paths.
> - Apply the closed-system First Law to ideal-gas processes ($C_n$, two-term $\Delta S$), vapor processes, throttling calorimeters, and incompressible calorimetry.

Full treatment and derivations: [[Energy, Work, Heat, and the First Law for Closed Systems]].

## 1. Terms

- **Total energy ($E$):** Sum of macroscopic and microscopic energy stored in a system; engineering tracks changes $\Delta E$.
- **Kinetic ($\text{KE}$) and potential ($\text{PE}$) energy:** Organized macroscopic energy tied to bulk speed $V$ and elevation $z$.
- **Internal energy ($U$):** Disorganized microscopic energy covering sensible (molecular motion), latent (phase bonds), chemical (atomic bonds), and nuclear (fission/fusion) energy.
- **Enthalpy ($H$):** State property $H=U+PV$. Equals heat transfer only at constant pressure with no non-boundary work.
- **Mechanical energy ($e_{\text{mech}}$):** Fluid energy convertible directly and completely into shaft work by an ideal device, excluding thermal energy.
- **Heat ($Q$):** Boundary-crossing energy driven solely by a temperature difference. An **adiabatic** process has $Q=0$.
- **Sensible and latent heat:** Sensible heat changes temperature without phase change; latent heat changes phase at constant temperature.
- **Heat-transfer modes:** Conduction (lattice vibrations/electrons), convection (conduction plus fluid motion), and radiation (electromagnetic waves, no medium needed).
- **Work ($W$):** Boundary-crossing energy not driven by $\Delta T$ (shaft, piston, electrical current). Power $\dot{W}$ is work per unit time.
- **Point vs. path functions:** Properties ($P,V,T,U,H,S$) are point functions with exact differentials ($dU$). Heat and work are path functions ($\delta Q,\delta W$); write $W_{12}$, never $\Delta W$.
- **Quasi-equilibrium process:** Slow process with uniform internal pressure so boundary work equals $\int P,dV$.
- **Isentropic vs. adiabatic:** Isentropic requires adiabatic ($Q=0$) and internally reversible ($\Delta S=0$). Friction or throttling gives $Q=0$ with $\Delta S>0$.
- **Incompressible substance:** Solid or liquid modeled with constant $v$, giving $c_p=c_v=c$.
- **HHV vs. LHV:** Higher heating value condenses flue $\text{H}_2\text{O}$ to liquid; lower heating value leaves it as vapor.

![[1.5-01-energy-forms-macro-micro.png|420]]
*Total energy split into macroscopic and microscopic modes, enthalpy $H=U+PV$, and hydraulic potential drop. Adapted from Çengel & Boles Ch. 2, Figs. 2-5, 2-7, 2-14.*

## 2. Formulas

**Energy, heat, and transfer modes** $$e = u + \frac{V^2}{2} + gz, \qquad e_{\text{mech}} = \frac{P}{\rho} + \frac{V^2}{2} + gz, \qquad \dot{m} = \rho A_c V_{\text{avg}}$$

- Units: $u,h,e$ in $\text{kJ/kg}$ ($\text{Btu/lbm}$); $1\ \text{kJ/kg}=1000\ \text{m}^2/\text{s}^2$; $g=9.81\ \text{m/s}^2$ ($32.174\ \text{ft/s}^2$).
- Sensible and latent heat: $Q_s=mc\Delta T$, $Q_L=\pm mL$ ($c_w=4.186\ \text{kJ/(kg}\cdot\text{K)}$; $L_f=334\ \text{kJ/kg}$; $L_v=2257\ \text{kJ/kg}$).
- Transfer rates: $\dot{Q}_{\text{cond}}=-k_t A\frac{dT}{dx}$, $\dot{Q}_{\text{conv}}=hA(T_s-T_f)$, $\dot{Q}_{\text{rad}}=\varepsilon\sigma A(T_s^4-T_{\text{surr}}^4)$ ($\sigma=5.67\times10^{-8}\ \text{W/(m}^2\cdot\text{K}^4)$).

**First Law and sign convention** $$E_{\text{in}}-E_{\text{out}}=\Delta E_{\text{system}}, \qquad Q-W=\Delta U+\Delta\text{KE}+\Delta\text{PE}$$

- Formal ME convention: $Q_{\text{in}}>0$, $W_{\text{out}}>0$.
- Stationary closed system: $Q-W_{\text{other}}-W_b=\Delta U$. Constant $P$: $Q-W_{\text{other}}=\Delta H$. Cycle: $Q_{\text{net,in}}=W_{\text{net,out}}$.

![[1.5-02-heat-work-path-sign.png|420]]
*Formal sign convention versus in/out accounting, and path dependence of boundary work. Adapted from Çengel & Boles Ch. 2, Figs. 2-21, 2-22.*

**Work modes and conversions** $$\dot{W}_e=\mathbf{V}I=I^2R=\frac{\mathbf{V}^2}{R}, \qquad \dot{W}_{\text{sh}}=2\pi\dot{n}T, \qquad W_{\text{spring}}=\frac{1}{2}k(x_2^2-x_1^2)$$

- Film surface tension: $W_{\text{surface}}=2b\sigma_s\Delta x$; raising: $W_g=mg\Delta z$; acceleration: $W_a=\frac{1}{2}m(V_2^2-V_1^2)$; $\dot{n}=\text{rpm}/60$.
- Nonflow vs. steady-flow: $W_n=\int P,dV$, $W_s=-\int V,dP$.
- Conversions: $1\ \text{kPa}\cdot\text{m}^3=1\ \text{kJ}$; $1\ \text{Btu}=5.404\ \text{psia}\cdot\text{ft}^3=778.17\ \text{ft}\cdot\text{lbf}$; $1\ \text{hp}=0.7457\ \text{kW}=2545\ \text{Btu/h}$.

![[1.5-03-mechanical-work-forms.png|420]]
*Rotating shaft work, linear spring work area, and two-sided liquid film stretching. Adapted from Çengel & Boles Ch. 2, Figs. 2-29, 2-31, 2-34.*

**Efficiencies** $$\eta_{\text{pump-motor}}=\eta_p\eta_m=\frac{\Delta\dot{E}_{\text{mech,fluid}}}{\dot{W}_{\text{elec,in}}}, \qquad \eta_{\text{turbine-gen}}=\eta_t\eta_g=\frac{\dot{W}_{\text{elec,out}}}{|\Delta\dot{E}_{\text{mech,fluid}}|}$$

- Overall plant: $\eta_{\text{overall}}=\eta_{\text{comb}}\eta_{\text{th}}\eta_{\text{gen}}=\dot{W}_{\text{net,elec}}/(\text{HHV}\cdot\dot{m}_{\text{fuel}})$.
- Motor savings: $\Delta E=\dot{W}_{\text{shaft}}\cdot H\cdot LF\left(\frac{1}{\eta_{\text{st}}}-\frac{1}{\eta_{\text{eff}}}\right)$.

![[1.5-04-first-law-energy-balance.png|420]]
*Closed-system cycle ($W_{\text{net,out}}=Q_{\text{net,in}}$) and turbine-generator efficiency chain. Adapted from Çengel & Boles Ch. 2, Figs. 2-42, 2-52.*

**Ideal-gas relations and nonflow processes** ($c_p-c_v=R$, $k=c_p/c_v$) $$\Delta U=mc_{v,\text{avg}}\Delta T, \quad \Delta H=mc_{p,\text{avg}}\Delta T, \quad \Delta S=mc_v\ln\frac{T_2}{T_1}+mR\ln\frac{V_2}{V_1}=mc_p\ln\frac{T_2}{T_1}-mR\ln\frac{P_2}{P_1}$$

| Process | Law | $W_n$ | $Q$ | $\Delta S$ |
| :---- | :---- | :---- | :---- | :---- |
| Isometric ($V=C$) | $P_1/T_1=P_2/T_2$ | $0$ | $mc_v\Delta T$ | $mc_v\ln(T_2/T_1)$ |
| Isobaric ($P=C$) | $V_1/T_1=V_2/T_2$ | $P\Delta V=mR\Delta T$ | $mc_p\Delta T$ | $mc_p\ln(T_2/T_1)$ |
| Isothermal ($T=C$) | $P_1V_1=P_2V_2$ | $P_1V_1\ln(V_2/V_1)$ | $W_n$ | $mR\ln(V_2/V_1)$ |
| Isentropic ($S=C$) | $PV^k=C$ | $(P_2V_2-P_1V_1)/(1-k)$ | $0$ | $0$ |
| Polytropic ($PV^n=C$) | $T_2/T_1=(P_2/P_1)^{(n-1)/n}$ | $(P_2V_2-P_1V_1)/(1-n)$ | $mC_n\Delta T$ | $mC_n\ln(T_2/T_1)$ |

- Polytropic specific heat: $C_n=c_v\frac{k-n}{1-n}$ (ideal gas, constant $c_v,k$). Steady-flow ratio: $W_s=nW_n$.

![[1.5-05-boundary-work-spring-stops.png|420]]
*Linear-spring expansion trapezoid (left) and piston-on-stops path (right).*

**Vapors, throttling, and incompressible substances**

- Vapors: read $u,h,v,s$ from steam tables; wet mixture $y=y_f+xy_{fg}$; isentropic $W_n=m(u_1-u_2)$; polytropic $W_n=(P_2V_2-P_1V_1)/(1-n)$, $Q=\Delta U+W_n$.
- Throttling calorimeter: $h_1=h_2=h_{f1}+x_1h_{fg1}\approx h_{g2}+c_{p,\text{steam}}(t_2-t_{\text{sat},2})$ ($c_{p,\text{steam}}\approx 1.996\ \text{kJ/(kg}\cdot\text{K)}$ near $1\ \text{atm}$).
- Solids/liquids: $\Delta u=c_{\text{avg}}\Delta T$, $\Delta h=c_{\text{avg}}\Delta T+v\Delta P$; compressed liquid $h_{@P,T}\approx h_{f@T}+v_{f@T}(P-P_{\text{sat}@T})$.
- Calorimetry (no work, no phase change): $m_hc_h(T_h-T_{\text{eq}})=m_cc_c(T_{\text{eq}}-T_c)$.

![[1.5-06-incompressible-calorimetry.png|420]]
*Compressed-liquid enthalpy approximations at $100{}^\circ\text{C}$, $15\ \text{MPa}$ (left) and iron-water equilibration (right).*

## 3. Worked answers

**1. Shaft power (Ex. 3).** $T=200\ \text{N}\cdot\text{m}$, $\dot{n}=4000\ \text{rpm}$. $$\dot{n}=4000/60=66.67\ \text{rev/s}$$ $$\dot{W}_{\text{sh}}=2\pi(66.67)(200)/1000=\boxed{83.78\ \text{kW}\ (112.3\ \text{hp})}$$

**2. Hydro turbine-generator (Ex. 7).** $\Delta z=70\ \text{m}$, $\dot{m}=1500\ \text{kg/s}$, $\dot{W}_{\text{sh}}=800\ \text{kW}$, $\dot{W}_{\text{elec}}=750\ \text{kW}$. $$|\Delta\dot{E}_{\text{mech}}|=(1500)(9.81)(70)/1000=1030.1\ \text{kW}$$ $$\eta_t=800/1030.1=\boxed{77.7\%}, \qquad \eta_{tg}=750/1030.1=\boxed{72.8\%}$$

**3. Isothermal compression (Ex. 10).** $P_1=100\ \text{kPa}$, $V_1=0.4\ \text{m}^3$, $V_2=0.1\ \text{m}^3$. $$W_b=(100\ \text{kPa})(0.4\ \text{m}^3)\ln(0.1/0.4)=\boxed{-55.45\ \text{kJ}}$$

**4. Linear spring (Ex. 11).** $V_1=0.05\ \text{m}^3$, $V_2=0.10\ \text{m}^3$, $P_1=200\ \text{kPa}$, $k=150\ \text{kN/m}$, $A=0.25\ \text{m}^2$. $$x_2=(0.10-0.05)/0.25=0.20\ \text{m}, \quad P_2=200+(150\times0.20)/0.25=\boxed{320\ \text{kPa}}$$ $$W_{\text{total}}=\frac{200+320}{2}(0.05)=\boxed{13.0\ \text{kJ}}, \quad W_{\text{spring}}=\frac{1}{2}(150)(0.20)^2=\boxed{3.0\ \text{kJ}}$$

**5. Piston on stops (Ex. 12).** Air, $V_1=0.4\ \text{m}^3$, $P_1=150\ \text{kPa}$, $T_1=300\ \text{K}$, $P_{\text{lift}}=350\ \text{kPa}$, $V_3=0.8\ \text{m}^3$, $u_1=214.07\ \text{kJ/kg}$, $u_3=1113.52\ \text{kJ/kg}$. $$T_3=300\times\frac{350\times0.8}{150\times0.4}=\boxed{1400\ \text{K}}, \quad W_{13}=350(0.8-0.4)=\boxed{140.0\ \text{kJ}}$$ $$m=\frac{150\times0.4}{0.287\times300}=0.6969\ \text{kg}, \quad Q_{\text{in}}=0.6969(1113.52-214.07)+140.0=\boxed{766.8\ \text{kJ}}$$

**6. Polytropic air with $C_n$ (Ex. 15).** $m=1\ \text{kg}$, $T_1=305.15\ \text{K}$, $P_2/P_1=0.5$, $n=1.25$, $k=1.40$, $R=0.287\ \text{kJ/(kg}\cdot\text{K)}$, $c_v=0.7175\ \text{kJ/(kg}\cdot\text{K)}$. $$T_2=305.15(0.5)^{0.20}=\boxed{265.65\ \text{K}}, \quad W_n=\frac{0.287(265.65-305.15)}{1-1.25}=\boxed{+45.35\ \text{kJ}}$$ $$C_n=0.7175\frac{1.40-1.25}{1-1.25}=-0.4305\ \text{kJ/(kg}\cdot\text{K)}, \quad Q=-0.4305(-39.50)=\boxed{+17.01\ \text{kJ}}$$

**7. Compressed liquid (Ex. 18).** Water, $100{}^\circ\text{C}$, $15\ \text{MPa}$; $h_{\text{exact}}=430.39\ \text{kJ/kg}$, $P_{\text{sat}}=101.42\ \text{kPa}$, $h_f=419.17\ \text{kJ/kg}$, $v\approx0.001\ \text{m}^3/\text{kg}$. $$h_{\text{sat}}=\boxed{419.17\ \text{kJ/kg}}\ (-2.61\%), \quad h_{\text{corr}}=419.17+0.001(15000-101.42)=\boxed{434.07\ \text{kJ/kg}}\ (+0.85\%)$$

**8. Calorimetry (Ex. 19).** $50\ \text{kg}$ iron ($c=0.45$, $80{}^\circ\text{C}$), $0.5\ \text{m}^3$ water ($v=0.001$, $c=4.18$, $25{}^\circ\text{C}$). $$m_w=0.5/0.001=500\ \text{kg}, \quad 22.5(T_{\text{eq}}-80)+2090(T_{\text{eq}}-25)=0 \implies T_{\text{eq}}=\boxed{25.59{}^\circ\text{C}}$$

## 4. Traps

1. **Missing the $1000$ divisor on $\text{KE}$ and $\text{PE}$:** $V^2/2$ and $gz$ in SI give $\text{J/kg}$, not $\text{kJ/kg}$.
2. **Work sign convention:** ME board thermo uses $W_{\text{out}}>0$ in $Q-W=\Delta U$; compression gives negative $W_b$.
3. **Treating $Q$ or $W$ as stored properties:** Never write $\Delta Q$ or $\Delta W$. Energy is stored as $U,\text{KE},\text{PE}$.
4. **Boundary placement on electric heaters:** Including the wire makes input $W_{e,\text{in}}$ ($Q=0$); excluding it makes input $Q_{\text{in}}$ ($W=0$).
5. **Using $Q=\Delta H$ when $P$ varies:** Fails for spring-loaded pistons and piston-on-stops heating.
6. **Boundary work on unrestrained expansion:** Vacuum offers zero resisting pressure, so $W_b=0$ even when $V_2>V_1$.
7. **Equating adiabatic with isentropic:** Adiabatic means $Q=0$ only; throttling and stirring give $\Delta S>0$.
8. **One-term $\Delta S$ on isothermal/polytropic paths:** $mc_p\ln(T_2/T_1)$ misses the pressure or volume term.
9. **Ideal-gas equations on vapors:** Never apply $PV=mRT$, $\Delta u=c_v\Delta T$, $Q=mC_n\Delta T$, or $Q=W_n$ to steam.
10. **English $P,dV$ factor:** Divide $\text{psia}\cdot\text{ft}^3$ by $5.404$ for $\text{Btu}$.
11. **Shaft speed and liquid films:** Convert $\text{rpm}$ to $\text{rev/s}$ ($\div 60$), and multiply stretched film area by $2$ for both surfaces.
12. **Skipping latent heat:** Check if water crosses $0{}^\circ\text{C}$ ($334\ \text{kJ/kg}$) or $100{}^\circ\text{C}$ ($2257\ \text{kJ/kg}$) in calorimetry.
