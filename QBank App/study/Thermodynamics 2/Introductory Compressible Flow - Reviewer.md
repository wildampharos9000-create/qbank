---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Fluid flow & energy equations"
drill: thermo2-introductory-compressible-flow
board-subject: PIPE
tags:
  - thermodynamics-2
  - compressible-flow
  - nozzles
  - shock-waves
  - steam-nozzles
  - reviewer
---

# Introductory Compressible Flow - Reviewer

> [!abstract] What this lesson asks for
> - Stagnation properties ($h_0$, $T_0$, $P_0$), speed of sound ($c$), and Mach number ($\text{Ma}$) regimes.
> - One-dimensional isentropic ratios, critical properties ($P^*/P_0$, $T^*/T_0$, $A/A^*$), choking, and maximum mass flow in converging and C-D nozzles.
> - Normal shocks, oblique shocks, Mach angle, Fanno and Rayleigh lines, and Rayleigh thermal choking.
> - Steam nozzle sizing using critical pressure ratios (0.546 superheated, 0.577 saturated), enthalpy drops, $\eta_N$, and $C_v$.

Full treatment, derivations, and complete worked steps: [[Introductory Compressible Flow]].

## 1. Terms

- **Stagnation (total) enthalpy ($h_0$):** Enthalpy when a stream is brought to rest adiabatically with no shaft work ($h_0 = h + V^2/2$). Constant through adiabatic nozzles and diffusers; $P_0$ stays constant only if reversible.
- **Dynamic temperature:** Temperature rise $V^2/(2c_p)$ from stopping a gas; a stationary probe reads $T_0$, not static $T$.
- **Speed of sound ($c$):** Speed of a weak isentropic pressure wave ($c = \sqrt{kRT}$ for an ideal gas, depending on local $T$ only).
- **Mach number ($\text{Ma}$):** Ratio $V/c$. Regimes: subsonic ($\text{Ma}<1$), sonic ($\text{Ma}=1$), transonic ($\approx 0.8\text{ to }1.2$), supersonic ($\text{Ma}>1$), hypersonic ($\text{Ma}>5$).
- **Critical properties ($T^*, P^*, \rho^*, A^*$):** Flow properties where $\text{Ma}=1$ at the throat, not the substance's critical point.
- **Choked flow:** Condition where $\text{Ma}=1$ at the throat and mass flow reaches $\dot m_{\max}$; lower back pressure cannot travel upstream or raise $\dot m$.
- **Converging-diverging (de Laval) nozzle:** Converges to a sonic throat and diverges to accelerate supersonic flow because density falls faster than area increases.
- **Normal shock:** Thin, adiabatic, irreversible jump perpendicular to supersonic flow ($\text{Ma}_1>1$). Always leaves $\text{Ma}_2<1$; $P$, $T$, $\rho$, and $s$ rise, $P_0$ falls, and $T_0$ stays constant.
- **Fanno and Rayleigh lines:** Fanno has constant $h_0$ and mass flux $\rho V$ (adiabatic duct with friction); Rayleigh has constant $\rho V$ and impulse $P+\rho V^2$ (frictionless duct with heat transfer). Both peak in entropy at $\text{Ma}=1$, and their two intersections give normal-shock states.
- **Oblique shock and Prandtl-Meyer expansion:** Supersonic flow turning into itself forms an oblique shock ($\beta>\theta$; weak shock is default, usually $\text{Ma}_2>1$); turning away forms an isentropic expansion fan.
- **Thermal choking:** Rayleigh heating limit where exit $\text{Ma}$ hits 1 at $q_{\max} = c_p(T_0^* - T_{01})$.
- **Supersaturated steam and Wilson line:** Rapidly expanding steam delays condensation below saturation until the Wilson line at $x \approx 0.96$ (4 % moisture).
- **Nozzle efficiency ($\eta_N$) and velocity coefficient ($C_v$):** $\eta_N = (h_{01}-h_2)/(h_{01}-h_{2s})$ (kinetic-energy ratio); $C_v = V_2/V_{2s} = \sqrt{\eta_N}$.

![[2.6-04-nozzle-diffuser-trends.png|420]]
*Duct shape and flow trends for subsonic and supersonic nozzles and diffusers. Cengel Fig. 17-17, p. 849.*

| C-D back pressure | Flow state inside nozzle | Mass flow |
| :---- | :---- | :---- |
| $P_b = P_0$ (A) | No flow | Zero |
| $P_0 > P_b > P_C$ (B) | Subsonic throughout (venturi) | Below $\dot m_{\max}$ |
| $P_b = P_C$ (C) | Sonic throat, subsonic exit | $\dot m_{\max}$ (choked) |
| $P_C > P_b > P_E$ (D) | Normal shock in diverging section | $\dot m_{\max}$ (choked) |
| $P_b = P_E$ (E) | Normal shock at exit plane | $\dot m_{\max}$ (choked) |
| $P_b = P_F$ (F) | Isentropic supersonic exit (design) | $\dot m_{\max}$ (choked) |

![[2.6-09-cd-nozzle-back-pressure.png|420]]
*Pressure along a C-D nozzle ($A_e/A_t = 1.6875$) across back-pressure regimes A to F. Cengel Fig. 17-27, p. 857.*

> [!tip] Quick fact Air ($k=1.4$, $R=0.287\ \text{kJ/kg}\cdot\text{K}$, $c_p=1.005\ \text{kJ/kg}\cdot\text{K}$): $P^*/P_0=0.5283$, $T^*/T_0=0.8333$, $\rho^*/\rho_0=0.6339$. Steam: $P^*/P_0=0.546$ (superheated) and $0.577$ (saturated, board).

## 2. Formulas

Units: $T$ in K, $P$ in kPa (Pa in SI base equations), $V$ and $c$ in m/s, $h$ in kJ/kg, $A$ in $\text{m}^2$, $R=287\ \text{J/kg}\cdot\text{K}$ for air in $\sqrt{kRT}$.

### Stagnation, sound, and isentropic flow

$$h_0 = h + \frac{V^2}{2000}, \quad T_0 = T + \frac{V^2}{2000,c_p}, \quad \frac{P_0}{P} = \left(\frac{T_0}{T}\right)^{k/(k-1)}, \quad c = \sqrt{kRT}, \quad \text{Ma} = \frac{V}{c}$$

$$\frac{dA}{A} = -\frac{dV}{V}\left(1 - \text{Ma}^2\right), \quad \frac{T_0}{T} = 1 + \frac{k-1}{2}\text{Ma}^2, \quad \frac{P_0}{P} = \left[1 + \frac{k-1}{2}\text{Ma}^2\right]^{k/(k-1)}$$

$$\frac{T^*}{T_0} = \frac{2}{k+1}, \quad \frac{P^*}{P_0} = \left(\frac{2}{k+1}\right)^{k/(k-1)}, \quad \frac{\rho^*}{\rho_0} = \left(\frac{2}{k+1}\right)^{1/(k-1)}$$

![[2.6-06-static-to-stagnation-ratios.png|420]]
*$T/T_0$, $P/P_0$, and $\rho/\rho_0$ against Mach number for air ($k=1.4$). Cengel Eqs. 17-18 to 17-23, p. 850.*

$$\frac{A}{A^*} = \frac{1}{\text{Ma}}\left[\frac{2}{k+1}\left(1 + \frac{k-1}{2}\text{Ma}^2\right)\right]^{(k+1)/[2(k-1)]}, \quad \dot m_{\max} = A^* P_0 \sqrt{\frac{k}{RT_0}}\left(\frac{2}{k+1}\right)^{(k+1)/[2(k-1)]}$$

Air SI base units ($A^*$ in $\text{m}^2$, $P_0$ in Pa, $T_0$ in K): $\dot m_{\max} = 0.0404,A^* P_0 / \sqrt{T_0}\ \text{kg/s}$. Converging nozzle: $P_e = \max(P_b, P^*)$.

![[2.6-08-mass-flow-vs-back-pressure.png|420]]
*Mass flow rate and exit pressure against back pressure for converging (left) and C-D (right) nozzles. Cengel Fig. 17-21, p. 853.*

### Shocks and Rayleigh flow

Normal shock ($\text{Ma}_1>1$, $T_{01}=T_{02}$, $A_2^* = A_1^* P_{01}/P_{02}$):

$$\text{Ma}_2^2 = \frac{(k-1)\text{Ma}_1^2 + 2}{2k,\text{Ma}_1^2 - (k-1)}, \quad \frac{P_2}{P_1} = \frac{2k,\text{Ma}_1^2 - k + 1}{k + 1}, \quad \frac{T_2}{T_1} = \frac{2 + (k-1)\text{Ma}_1^2}{2 + (k-1)\text{Ma}_2^2}$$

Entropy rise: $s_2 - s_1 = c_p\ln(T_2/T_1) - R\ln(P_2/P_1) > 0$. Oblique shock: $\text{Ma}_{1,n} = \text{Ma}_1\sin\beta$, $\text{Ma}_2 = \text{Ma}_{2,n}/\sin(\beta-\theta)$, Mach angle $\mu = \sin^{-1}(1/\text{Ma}_1)$.

Rayleigh flow ($q = c_p(T_{02}-T_{01})$, $q_{\max} = c_p(T_0^*-T_{01})$, max static $T$ at $\text{Ma}=1/\sqrt{k}=0.845$):

$$\frac{P}{P^*} = \frac{1+k}{1+k\text{Ma}^2}, \quad \frac{T}{T^*} = \left[\frac{\text{Ma}(1+k)}{1+k\text{Ma}^2}\right]^2, \quad \frac{T_0}{T_0^*} = \frac{(k+1)\text{Ma}^2[2 + (k-1)\text{Ma}^2]}{(1+k\text{Ma}^2)^2}$$

### Steam nozzles

$$V_2 = \sqrt{V_1^2 + 2000,(h_1 - h_2)}, \quad \eta_N = \frac{h_{01} - h_2}{h_{01} - h_{2s}} = \frac{V_2^2}{V_{2s}^2}, \quad C_v = \sqrt{\eta_N}, \quad A = \frac{\dot m v}{V}$$

With $V_1 \approx 0$: $V_2 = 44.72\sqrt{\Delta h}$ ($\text{kJ/kg}$) or $91.51\sqrt{\Delta h}$ ($\text{kcal/kg}$). Critical ratio: $0.546$ superheated ($k=1.3$); $0.577$ saturated (board $n=1.135$; Cengel $0.576$, $k=1.14$).

![[2.6-15-steam-nozzle-hs.png|420]]
*Steam nozzle expansion on $h$-$s$ showing isentropic drop (1-t-2s), actual exit (2), and Wilson line ($x=0.96$). Cengel Figs. 17-61 and 17-62, pp. 884 and 886.*

## 3. Worked answers

### 1. Aircraft diffuser and compressor work (Cengel Ex. 17-1)

Given: air, $V_1=250\ \text{m/s}$, $P_1=54.05\ \text{kPa}$, $T_1=255.7\ \text{K}$, isentropic diffuser, compressor $P_{02}/P_{01}=8$. Find $P_{01}$ and $w_{\text{in}}$.

$$T_{01} = 255.7 + \frac{250^2}{2000(1.005)} = 286.8\ \text{K}$$ $$P_{01} = 54.05\left(\frac{286.8}{255.7}\right)^{3.5} = \boxed{80.77\ \text{kPa}}$$ $$T_{02} = 286.8(8)^{0.2857} = 519.5\ \text{K}$$ $$w_{\text{in}} = 1.005(519.5 - 286.8) = \boxed{233.9\ \text{kJ/kg}}$$

### 2. Converging nozzle, subsonic vs. choked (Cengel Ex. 17-5)

Given: air at $P_1=1000\ \text{kPa}$, $T_1=873\ \text{K}$, $V_1=150\ \text{m/s}$, $A_t=50\times 10^{-4}\ \text{m}^2$. Find $\dot m$ at (a) $P_b=700\ \text{kPa}$ and (b) $P_b=400\ \text{kPa}$.

$$T_0 = 873 + \frac{150^2}{2000(1.005)} = 884.2\ \text{K}, \quad P_0 = 1000\left(\frac{884.2}{873}\right)^{3.5} = 1045.6\ \text{kPa}$$ $$P^* = 0.5283(1045.6) = 552.4\ \text{kPa}$$ (a) $P_b=700\ \text{kPa} > P^*$ (unchoked, $P_t=700\ \text{kPa}$): $$\text{Ma}_t = \sqrt{5\left[(1045.6/700)^{0.2857} - 1\right]} = 0.7794, \quad T_t = \frac{884.2}{1 + 0.2(0.7794)^2} = 788.4\ \text{K}$$ $$\rho_t = \frac{700}{0.287(788.4)} = 3.094\ \text{kg/m}^3, \quad V_t = 0.7794\sqrt{1.4(287)(788.4)} = 438.7\ \text{m/s}$$ $$\dot m = (3.094)(50\times 10^{-4})(438.7) = \boxed{6.78\ \text{kg/s}}$$[^1] (b) $P_b=400\ \text{kPa} < P^*$ (choked): $$\dot m_{\max} = \frac{0.040418(50\times 10^{-4})(1.0456\times 10^6)}{\sqrt{884.2}} = \boxed{7.11\ \text{kg/s}}$$

### 3. C-D nozzle and exit normal shock (Cengel Ex. 17-7 & 17-9)

Given: air at $P_0=1000\ \text{kPa}$, $T_0=800\ \text{K}$, $A_t=20\ \text{cm}^2$, exit $\text{Ma}_e=2.0$, normal shock at exit plane. Find $\dot m$, $A_e$, $P_2$, $T_2$, $P_{02}$, and $V_2$.

$$P^* = 528.3\ \text{kPa}, \quad T^* = 666.7\ \text{K}, \quad \rho^* = \frac{528.3}{0.287(666.7)} = 2.761\ \text{kg/m}^3, \quad V^* = 517.6\ \text{m/s}$$ $$\dot m = (2.761)(20\times 10^{-4})(517.6) = \boxed{2.86\ \text{kg/s}}, \quad A_e = 1.6875(20) = \boxed{33.75\ \text{cm}^2}$$ $$P_1 = \frac{1000}{(1.8)^{3.5}} = 127.8\ \text{kPa}, \quad T_1 = \frac{800}{1.8} = 444.4\ \text{K}$$ $$\text{Ma}_2 = \sqrt{\frac{0.4(4)+2}{2.8(4)-0.4}} = 0.5774, \quad \frac{P_2}{P_1} = \frac{2.8(4)-0.4}{2.4} = 4.500$$ $$P_2 = 4.500(127.8) = \boxed{575.1\ \text{kPa}}, \quad T_2 = 444.4\left(\frac{3.6}{2.1333}\right) = \boxed{750.0\ \text{K}}$$ $$P_{02} = 575.1(1.0667)^{3.5} = \boxed{720.9\ \text{kPa}}, \quad V_2 = 0.5774\sqrt{1.4(287)(750.0)} = \boxed{316.9\ \text{m/s}}$$

### 4. Combustor Rayleigh heating and choking limit

Given: air at $\text{Ma}_1=0.3$, $T_1=400\ \text{K}$, $P_1=300\ \text{kPa}$, $q=500\ \text{kJ/kg}$. Find $\text{Ma}_2$, $T_2$, $P_2$, and $q_{\max}$.

$$T_{01} = 400[1 + 0.2(0.3)^2] = 407.2\ \text{K}, \quad \frac{T_{01}}{T_0^*} = 0.3469 \implies T_0^* = 1174.0\ \text{K}$$ $$T_{02} = 407.2 + \frac{500}{1.005} = 904.7\ \text{K}, \quad \frac{T_{02}}{T_0^*} = 0.7707 \implies \boxed{\text{Ma}_2 = 0.559}$$ $$T_2 = 400\left(\frac{0.8705}{0.4089}\right) = \boxed{851.6\ \text{K}}, \quad P_2 = 300\left(\frac{1.6705}{2.1314}\right) = \boxed{235.1\ \text{kPa}}$$ $$q_{\max} = 1.005(1174.0 - 407.2) = \boxed{770.6\ \text{kJ/kg}}$$

### 5. Superheated steam nozzle with efficiency

Given: steam at $1.5\ \text{MPa}$, $350\ ^\circ\text{C}$ ($h_1=3148.0\ \text{kJ/kg}$, $s_1=7.1036\ \text{kJ/kg}\cdot\text{K}$), $\dot m=1\ \text{kg/s}$, $P_2=100\ \text{kPa}$, $\eta_N=92\%$. IAPWS-95: at $819\ \text{kPa}$ and $s_1$, $h_t=2989.8\ \text{kJ/kg}$, $v_t=0.29761\ \text{m}^3/\text{kg}$; at $100\ \text{kPa}$ and $s_1$, $h_{2s}=2579.8\ \text{kJ/kg}$; at $100\ \text{kPa}$ and $h_2$, $\rho_2=0.604\ \text{kg/m}^3$. Find nozzle type, $A_t$, $V_2$, $C_v$, and $A_2$.

$$\frac{P_b}{P_1} = \frac{100}{1500} = 0.0667 < 0.546 \implies \boxed{\text{C-D nozzle}}, \quad P_t = 0.546(1500) = 819.0\ \text{kPa}$$ $$V_t = \sqrt{2000(3148.0 - 2989.8)} = 562.5\ \text{m/s}, \quad A_t = \frac{1(0.29761)}{562.5} = \boxed{5.29\ \text{cm}^2}$$ $$V_{2s} = \sqrt{2000(3148.0 - 2579.8)} = 1066.0\ \text{m/s}, \quad C_v = \sqrt{0.92} = \boxed{0.959}$$ $$V_2 = 0.9592(1066.0) = \boxed{1022.5\ \text{m/s}}, \quad A_2 = \frac{1}{(0.604)(1022.5)} = \boxed{16.19\ \text{cm}^2}$$

## 4. Traps

- **Converging nozzle below $P^*$:** Exit pressure is $\max(P_b, P^*)$; expanding to $P_b < P^*$ overstates exit velocity.
- **Choked vs. supersonic:** A C-D nozzle chokes at $P_C$ (well above $0.5283 P_0$), but its exit stays subsonic until $P_b \le P_E$.
- **Shock and mass flow:** A shock downstream of a sonic throat lowers $P_0$ and shifts $A^*$, but leaves $\dot m_{\max}$ unchanged.
- **Factor of 1000:** Use $V^2/(2000,c_p)$ in K, $V^2/2000$ in kJ/kg, and $R$ in $\text{J/kg}\cdot\text{K}$ ($287$ for air) inside $\sqrt{kRT}$.
- **Gas constants:** Hot combustion gases use $k=1.33$, superheated steam $1.30$, $\text{CO}_2$ $1.289$, helium $1.667$; do not default to $1.4$.
- **Two roots for $A/A^*$:** Every $A/A^* > 1$ has a subsonic and supersonic Mach root; match the operating regime.
- **Nozzle efficiency on velocity:** Use $V_2 = \sqrt{\eta_N},V_{2s}$, never $\eta_N V_{2s}$.
- **Oblique shock component:** Enter normal-shock relations with $\text{Ma}_{1,n} = \text{Ma}_1\sin\beta$, not $\text{Ma}_1$.
- **Rayleigh heating temperature drop:** Heating raises $T_0$ always, but lowers static $T$ between $\text{Ma}=0.845$ and $1$ (air).
- **Saturated steam ratio:** Philippine board books use $0.577$ ($n=1.135$); Cengel prints $0.576$ ($k=1.14$).

[^1]: Cengel p. 855 prints $6.77\ \text{kg/s}$ from rounded table values ($\text{Ma}_t=0.778$, $T_t/T_0=0.892$); exact evaluation gives $6.785\ \text{kg/s}$.
