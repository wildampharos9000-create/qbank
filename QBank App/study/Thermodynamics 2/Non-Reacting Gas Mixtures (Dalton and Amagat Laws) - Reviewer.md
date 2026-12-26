---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Gas power cycles"
drill: thermo2-non-reacting-gas-mixtures-dalton
board-subject: PIPE
tags:
  - thermodynamics-2
  - gas-mixtures
  - dalton-law
  - amagat-law
  - reviewer
---

# Non-Reacting Gas Mixtures (Dalton and Amagat Laws) - Reviewer

> [!abstract] What this lesson asks for
> - Convert between gravimetric (% by mass) and molar or volumetric (% by mole or volume) analyses and find $M_m$ and $R_m$.
> - Apply Dalton's law and Amagat's law to compute partial pressures, partial volumes, and mixture density.
> - Solve adiabatic mixing of rigid tanks ($\Delta U = 0$) and steady-flow streams ($\Delta H = 0$) for $T_m$, $P_m$, and $S_{\text{gen}}$.
> - Estimate high-pressure real-gas mixture volume via Kay's rule, Amagat + $Z$, Dalton + $Z$, and van der Waals mixing rules.
> - Compute $c_{p,m}$, $c_{v,m}$, $k_m$, turbine work, entropy of mixing, exergy destruction, minimum separation work, and moist-air humidity ratio.

Full treatment, derivations, and complete worked steps: [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]].

## 1. Terms

- **Non-reacting gas mixture:** A homogeneous gas blend with fixed composition during a process (no chemical reaction). Liquid or solid mixtures are solutions.
- **Gravimetric vs. molar (volumetric) analysis:** Gravimetric uses mass fraction ($\text{mf}_i = m_i / m_m$, % by weight); molar uses mole fraction ($y_i = N_i / N_m$, equal to % by volume for ideal gases).
- **Apparent molar mass ($M_m$):** Effective mixture molar mass ($m_m / N_m$), equal to the mole-weighted average of component molar masses.
- **Dalton's law of additive pressures:** Mixture pressure equals the sum of component pressures, each evaluated alone at mixture $T_m$ and $V_m$.
- **Amagat's law of additive volumes:** Mixture volume equals the sum of component volumes, each evaluated alone at mixture $T_m$ and $P_m$.
- **Partial pressure ($y_i P_m$) vs. component pressure ($P_i(T_m, V_m)$):** Equal for ideal gases ($y_i = P_i / P_m = V_i / V_m$), but unequal for real gases at high pressure.
- **Kay's rule:** Real-gas approximation treating a mixture as one pseudopure gas with mole-weighted $T'_{\text{cr},m}$ and $P'_{\text{cr},m}$ (within about 10%).
- **Gibbs-Dalton law:** Each ideal-gas component behaves as if alone at $T_m$ and $V_m$ (or $T_m$ and $P_i$); $u_i, h_i$ depend only on $T_m$, while $s_i$ depends on $T_m$ and $P_i$.
- **Entropy of mixing ($\Delta S_{\text{mix}}$) and Gibbs paradox:** Distinct ideal gases mixing adiabatically at equal $T$ and $P$ give $\Delta S_{\text{mix}} > 0$; applying this formula to identical gases falsely predicts $\Delta S > 0$ when true $\Delta S = 0$.

![[gas-mixtures-02-dalton-vs-amagat.webp|420]]
*Dalton's additive pressures at $(T_m, V_m)$ vs. Amagat's additive volumes at $(T_m, P_m)$. Based on Cengel Figs. 13-5 and 13-6.*

> [!tip] Quick fact Dry air is $21\%\ \text{O}_2$ and $79\%\ \text{N}_2$ by volume (mole), or $23.2\%\ \text{O}_2$ and $76.8\%\ \text{N}2$ by mass, with $M{\text{air}} \approx 28.97\ \text{kg/kmol}$ and $R_{\text{air}} = 0.287\ \text{kJ}/(\text{kg}\cdot\text{K})$.

## 2. Formulas

Symbols: $m_i$ mass ($\text{kg}$), $N_i$ moles ($\text{kmol}$), $M_i$ molar mass ($\text{kg/kmol}$), $R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$, $P$ absolute pressure ($\text{kPaa}$), $T$ absolute temperature ($\text{K}$), $V$ volume ($\text{m}^3$).

### Composition and $P$-$v$-$T$ relations

$$\text{mf}_i = \frac{m_i}{m_m} = y_i \frac{M_i}{M_m}, \qquad y_i = \frac{N_i}{N_m}, \qquad M_m = \sum_{i=1}^{k} y_i M_i = \frac{1}{\sum_{i=1}^{k} (\text{mf}_i / M_i)}, \qquad R_m = \frac{R_u}{M_m} = \sum_{i=1}^{k} \text{mf}_i R_i$$

![[gas-mixtures-01-composition-conversion.webp|420]]
*Mass vs. mole fractions and two-way conversion workflow. Data from Cengel Example 13-1.*

Dalton and Amagat: $P_m = \sum P_i(T_m, V_m)$, $\quad V_m = \sum V_i(T_m, P_m)$.

Ideal gas only: $P_i / P_m = V_i / V_m = N_i / N_m = y_i$, $\quad P_i = y_i P_m$, $\quad \rho_m = P_m / (R_m T_m)$.

Real-gas compressibility, Kay's rule, and van der Waals mixing rules:

$$P_m V_m = Z_m N_m R_u T_m, \qquad Z_m = \sum_{i=1}^{k} y_i Z_i$$

$$T'_{\text{cr},m} = \sum_{i=1}^{k} y_i T_{\text{cr},i}, \qquad P'_{\text{cr},m} = \sum_{i=1}^{k} y_i P_{\text{cr},i}, \qquad a_m = \left(\sum_{i=1}^{k} y_i a_i^{1/2}\right)^2, \qquad b_m = \sum_{i=1}^{k} y_i b_i$$

![[gas-mixtures-03-real-gas-models.webp|420]]
*High-pressure tank volume across Ideal, Kay, Dalton+$Z$, and Amagat+$Z$ models. Data from Cengel Example 13-2.*

### Mixture properties, adiabatic mixing, entropy, and moist air

$$c_{p,m} = \sum \text{mf}_i c_{p,i}, \qquad c_{v,m} = \sum \text{mf}_i c_{v,i}, \qquad R_m = c_{p,m} - c_{v,m}, \qquad k_m = \frac{c_{p,m}}{c_{v,m}} = \frac{\bar{c}_{p,m}}{\bar{c}_{v,m}}$$

Molar forms use $y_i$: $\bar{u}_m = \sum y_i \bar{u}_i$, $\bar{h}_m = \sum y_i \bar{h}i$, $\bar{c}{p,m} = \sum y_i \bar{c}_{p,i}$.

$$T_m = \frac{\sum m_i c_{v,i} T_i}{\sum m_i c_{v,i}} \text{ (rigid tank)}, \qquad T_m = \frac{\sum \dot{m}_i c_{p,i} T_i}{\sum \dot{m}_i c_{p,i}} \text{ (steady flow)}$$

$$\Delta s_i \approx c_{p,i} \ln\frac{T_2}{T_1} - R_i \ln\frac{P_{i,2}}{P_{i,1}}, \qquad \Delta S_{\text{mix}} = -R_u \sum_{i=1}^{k} N_i \ln y_i, \qquad X_{\text{dest}} = W_{\text{min,sep}} = T_0 \Delta S_{\text{mix}}$$

Moist-air Dalton bridge ($P = P_a + P_v$): $\omega = 0.622,P_v / (P - P_v)$, $\quad \phi = P_v / P_g(T)$.

| Gas | $M_i$ ($\text{kg/kmol}$) | $R_i$ ($\text{kJ}/(\text{kg}\cdot\text{K})$) | $c_p$ ($\text{kJ}/(\text{kg}\cdot\text{K})$) | $c_v$ ($\text{kJ}/(\text{kg}\cdot\text{K})$) |
| :---- | :---- | :---- | :---- | :---- |
| $\text{H}_2$ | $2$ | $4.124$ | $14.307$ | $10.183$ |
| $\text{He}$ | $4$ | $2.0769$ | $5.1926$ | $3.1156$ |
| $\text{CH}_4$ | $16$ | $0.5182$ | $2.2537$ | $1.7354$ |
| $\text{N}_2$ | $28$ | $0.2968$ | $1.039$ | $0.743$ |
| $\text{O}_2$ | $32$ | $0.2598$ | $0.918$ | $0.658$ |
| $\text{CO}_2$ | $44$ | $0.1889$ | $0.846$ | $0.657$ |

## 3. Worked answers

### 3.1 Partial pressures and density from gravimetric analysis (PIPE Day 3 #3)

Given: $35\%\ \text{CO}_2$ ($M = 44$), $65\%\ \text{N}_2$ ($M = 28$) by mass at $101\ \text{kPaa}$, $25{}^\circ\text{C}$ ($298.15\ \text{K}$). Basis: $1\ \text{kg}$. $$n_{\text{CO}_2} = \frac{0.35}{44} = 0.007955\ \text{kmol}, \qquad n_{\text{N}_2} = \frac{0.65}{28} = 0.023214\ \text{kmol}, \qquad n_m = 0.031169\ \text{kmol}$$ $$y_{\text{CO}_2} = \frac{0.007955}{0.031169} = 0.2552, \qquad y_{\text{N}_2} = \frac{0.023214}{0.031169} = 0.7448$$ $$P_{\text{CO}_2} = 0.2552(101\ \text{kPaa}) = \boxed{25.78\ \text{kPaa}}[^1], \qquad P_{\text{N}_2} = 0.7448(101\ \text{kPaa}) = \boxed{75.22\ \text{kPaa}}$$ $$M_m = \frac{1}{0.031169} = 32.08\ \text{kg/kmol}, \qquad R_m = \frac{8.314}{32.083} = 0.2591\ \text{kJ}/(\text{kg}\cdot\text{K})$$ $$\rho_m = \frac{101\ \text{kPa}}{(0.2591\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K}))(298.15\ \text{K})} = \boxed{1.307\ \text{kg/m}^3}$$

### 3.2 Adiabatic mixing of two rigid tanks

Given: Tank A ($0.4\ \text{m}^3$, $\text{N}_2$, $300\ \text{kPa}$, $300\ \text{K}$); Tank B ($0.6\ \text{m}^3$, $\text{CO}_2$, $500\ \text{kPa}$, $450\ \text{K}$). $$m_{\text{N}_2} = \frac{300(0.4)}{0.2968(300)} = 1.3477\ \text{kg}, \qquad m_{\text{CO}_2} = \frac{500(0.6)}{0.1889(450)} = 3.5292\ \text{kg}$$ $$N_{\text{N}_2} = \frac{300(0.4)}{8.314(300)} = 0.04811\ \text{kmol}, \qquad N_{\text{CO}_2} = \frac{500(0.6)}{8.314(450)} = 0.08019\ \text{kmol}, \qquad N_m = 0.12830\ \text{kmol}$$ $$T_m = \frac{1.3477(0.743)(300) + 3.5292(0.657)(450)}{1.3477(0.743) + 3.5292(0.657)} = \boxed{404.8\ \text{K}}$$ $$P_m = \frac{(0.12830\ \text{kmol})(8.314)(404.76\ \text{K})}{1.00\ \text{m}^3} = \boxed{431.7\ \text{kPa}}$$ $$\Delta S_{\text{N}_2} = 1.3477\left(0.743\ln\frac{404.76}{300} + 0.2968\ln\frac{1.00}{0.40}\right) = 0.6664\ \text{kJ/K}$$ $$\Delta S_{\text{CO}_2} = 3.5292\left(0.657\ln\frac{404.76}{450} + 0.1889\ln\frac{1.00}{0.60}\right) = 0.0949\ \text{kJ/K}, \qquad S_{\text{gen}} = \boxed{0.761\ \text{kJ/K}}$$

### 3.3 Real-gas mixture volume (Cengel Ex. 13-2)

Given: $2\ \text{kmol}\ \text{N}_2$ ($T_{\text{cr}} = 126.2\ \text{K}, P_{\text{cr}} = 3.39\ \text{MPa}$) and $6\ \text{kmol}\ \text{CO}_2$ ($304.2\ \text{K}, 7.39\ \text{MPa}$) at $300\ \text{K}$, $15\ \text{MPa}$ ($y = 0.25, 0.75$). $$V_{\text{ideal}} = \frac{(8\ \text{kmol})(8.314)(300\ \text{K})}{15{,}000\ \text{kPa}} = \boxed{1.330\ \text{m}^3}$$ Kay: $T'_{\text{cr},m} = 259.7\ \text{K}$, $P'_{\text{cr},m} = 6.39\ \text{MPa}$, $T_{R,m} = 1.16$, $P_{R,m} = 2.35 \implies Z_m = 0.49$ (Fig. A-15b). $$V_{\text{Kay}} = 0.49(1.330\ \text{m}^3) = \boxed{0.652\ \text{m}^3}$$ Amagat + $Z$: $Z_{\text{N}_2} = 1.02$ ($T_R = 2.38, P_R = 4.42$); $Z_{\text{CO}_2} = 0.30$ ($T_R = 0.99, P_R = 2.03$). $$Z_m = 0.25(1.02) + 0.75(0.30) = 0.480, \qquad V_{\text{Amagat}} = 0.480(1.330\ \text{m}^3) = \boxed{0.638\ \text{m}^3}$$

### 3.4 Adiabatic gas-mixture turbine (Cengel Ex. 13-3)

Given: $\text{O}_2$ ($0.0625$), $\text{CO}_2$ ($0.625$), $\text{He}$ ($0.3125$) by mass; $1000\ \text{kPa}$, $600\ \text{K}$ to $100\ \text{kPa}$; $\eta_T = 90\%$, $T_0 = 298\ \text{K}$.

![[gas-mixtures-04-turbine-expansion-ts.webp|420]]
*$T$-$s$ diagram of the adiabatic $\text{O}_2$-$\text{CO}_2$-$\text{He}$ turbine expansion. Data from Cengel Example 13-3.*

$$c_{p,m} = 0.0625(0.918) + 0.625(0.846) + 0.3125(5.1926) = 2.2088\ \text{kJ}/(\text{kg}\cdot\text{K})$$ $$c_{v,m} = 0.0625(0.658) + 0.625(0.657) + 0.3125(3.1156) = 1.4254\ \text{kJ}/(\text{kg}\cdot\text{K})$$ $$R_m = 2.2088 - 1.4254 = 0.7834\ \text{kJ}/(\text{kg}\cdot\text{K}), \qquad k_m = \frac{2.2088}{1.4254} = 1.5496$$ $$T_{2s} = (600\ \text{K})\left(\frac{100}{1000}\right)^{0.5496/1.5496} = 265.13\ \text{K}, \qquad T_2 = 600 - 0.90(600 - 265.13) = 298.62\ \text{K}$$ $$w_{\text{out}} = (2.2088\ \text{kJ}/(\text{kg}\cdot\text{K}))(600 - 298.62)\ \text{K} = \boxed{665.7\ \text{kJ/kg}}$$ $$\Delta s = 2.2088\ln\frac{298.62}{600} - 0.7834\ln\frac{100}{1000} = 0.2627\ \text{kJ}/(\text{kg}\cdot\text{K})$$ $$x_{\text{dest}} = (298\ \text{K})(0.2627) = \boxed{78.3\ \text{kJ/kg}}, \qquad \eta_{II} = \frac{665.7}{665.7 + 78.3} = \boxed{89.5\%}$$

### 3.5 Entropy of mixing and minimum separation work (Cengel Ex. 13-4)

Given: $3\ \text{kmol}\ \text{O}_2$ and $5\ \text{kmol}\ \text{CO}_2$ separated at $298\ \text{K}$, $200\ \text{kPa}$.

![[gas-mixtures-05-entropy-of-mixing.webp|420]]
*Binary entropy of mixing $\Delta\bar{s}_{\text{mix}}/R_u$ peaking at $y_1 = 0.50$ ($\ln 2 \approx 0.693$) and partitioned-tank schematic. Data from Cengel Example 13-4.*

$$N_m = 8\ \text{kmol}, \qquad y_{\text{O}_2} = \frac{3}{8} = 0.375, \qquad y_{\text{CO}_2} = \frac{5}{8} = 0.625$$ $$\Delta S_m = -(8.314\ \text{kJ}/(\text{kmol}\cdot\text{K}))\left[3\ln(0.375) + 5\ln(0.625)\right] = \boxed{44.00\ \text{kJ/K}}$$ $$X_{\text{dest}} = W_{\text{min,sep}} = (298\ \text{K})(44.002\ \text{kJ/K}) = 13{,}113\ \text{kJ} = \boxed{13.11\ \text{MJ}}$$

## 4. Traps

- **Mass fraction in Dalton's law:** $P_i = y_i P_m$ always uses mole fraction, never mass fraction. Convert gravimetric % to mole % first.
- **Averaging $k_i$ directly:** $k_m \neq \sum \text{mf}_i k_i$ and $k_m \neq \sum y_i k_i$. Compute $c_{p,m}$ and $c_{v,m}$ first, then divide ($1.413$ vs. true $1.550$ in 3.4, an $8.8\%$ error).
- **Weight-basis mismatch:** Mass-basis $c_{p,i}, c_{v,i}, R_i, u_i, h_i$ use $\text{mf}_i$; molar $\bar{c}_{p,i}, M_i, Z_i$ use $y_i$.
- **Arithmetic $M_m$ from mass fractions:** Use the harmonic form $M_m = 1 / \sum(\text{mf}_i / M_i)$, never $\sum \text{mf}_i M_i$.
- **Swapping $c_v$ and $c_p$ in mixing:** Rigid tanks conserve $U$ (use $c_v$); steady-flow mixers conserve $H$ (use $c_p$).
- **Total vs. partial pressure in entropy:** When composition changes at constant $P$, use $P_{i,2}/P_{i,1} = y_i$, not $P_{m,2}/P_{m,1} = 1$. (Fixed composition, as in 3.4, cancels $y_i$.)
- **Gibbs paradox and $\log_{10}$:** Mixing identical gases at equal $T, P$ gives $\Delta S = 0$. Always use $\ln$, never $\log_{10}$.
- **Gauge pressure or Celsius:** Always convert to $\text{kPaa}$ ($\text{kPag} + 101.325$) and $\text{K}$ (${}^\circ\text{C} + 273.15$).
- **Ideal-gas Dalton at high pressure:** Near $T_{\text{cr}}$ and high $P_R$ (3.3), ideal-gas Dalton overpredicts volume by $>100\%$; use Amagat + $Z$ or Kay's rule.
- **Board rounding:** Philippine board keys use integer $M_i$ ($\text{O}_2 = 32, \text{N}_2 = 28, \text{CO}_2 = 44$) and $R_u = 8.314$, causing $\approx 0.1\%$ shifts vs. textbook tables.

[^1]: PIPE Day 3 problem #3 rounds $y_{\text{CO}_2}$ to $0.255$ and lists option A as $25.75\ \text{kPaa}$; full precision gives $25.78\ \text{kPaa}$.
