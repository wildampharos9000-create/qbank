---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Waves, sound, optics & modern physics"
drill: phys-geometric-and-physical-optics-wave
board-subject: MESL
tags:
  - physics-for-engineers
  - geometric-optics
  - physical-optics
  - special-relativity
  - modern-physics
  - reviewer
---

# Geometric and Physical Optics, Wave Interference, and Modern Physics - Reviewer

> [!abstract] What this lesson asks for
> - Speed of light $c$, optical energy balance, Snell's law, TIR, and photometry (lm, cd, lx).
> - Mirrors, thin lenses, lensmaker's equation, diopters, and optical instrument magnification.
> - Double-slit, thin-film phase shifts, single-slit diffraction, gratings, Rayleigh resolution, Malus's law, and Brewster's angle.
> - Special relativity: $\gamma$, time dilation, length contraction, relativistic $p$, $K$, and $E=mc^2$.
> - Blackbody radiation, photoelectric effect, Compton shift, de Broglie waves, Bohr hydrogen, atomic SI standards, and radioactive decay.

Full treatment: [[Geometric and Physical Optics, Wave Interference, and Modern Physics]].

## 1. Terms

- **Index of refraction ($n$):** Ratio $c/v = \lambda_0/\lambda_n$; frequency $f$ stays fixed across boundaries while wavelength shrinks.
- **Total internal reflection (TIR):** Complete reflection when light moves from denser to rarer medium ($n_1>n_2$) with $\theta_1>\theta_c$.
- **Optical fractions ($\alpha, \rho, \tau$):** Absorbed, reflected, and transmitted fractions of incident power; $\alpha+\rho+\tau=1$.
- **Photometry:** Luminous flux $\Phi_v$ (lm), intensity $I_v$ (cd = lm/sr), illuminance $E_v$ (lx = lm/m$^2$), and luminance $L_v$ (cd/m$^2$).
- **Real vs. virtual image:** Real images form where rays intersect ($s'>0$, inverted, projectable); virtual images form where extensions diverge ($s'<0$, upright).
- **Optical power ($P$):** Reciprocal of focal length in meters, in diopters ($\text{D}=\text{m}^{-1}$).
- **Coherence:** Equal frequency and constant phase difference, required for stationary interference.
- **Hard vs. soft reflection:** Reflecting off a higher-index medium adds a $\pi$ rad ($\lambda/2$) phase shift; reflecting off a lower-index medium adds $0$.
- **Proper time ($\Delta t_0$) and length ($L_0$):** Measured in the frame at rest with respect to the clock or object.
- **Blackbody:** Ideal absorber and emitter ($\varepsilon=1$) whose spectrum depends only on temperature $T$.
- **Work function ($\phi$) and stopping potential ($V_0$):** Minimum energy to eject an electron and the reverse voltage that halts the fastest photoelectrons.
- **Nuclear radiation:** Alpha (${}^4_2\text{He}$, $+2e$, paper), beta ($e^\pm$, thin Al), and gamma (photons, zero mass/charge, non-material, thick lead/concrete).
- **Atomic standards and devices:** SI second is $9{,}192{,}631{,}770$ periods of Cs-133 radiation; the 1960 to 1983 Kr-86 meter was $1{,}650{,}763.73$ vacuum wavelengths. Scintillation counters detect beta, X-ray, and gamma rays; tokamaks magnetically confine fusion plasma.

## 2. Formulas

**Refraction, balance, and photometry** ($c=2.998\times10^8\text{ m/s}$, $1\text{ \AA}=10^{-10}\text{ m}$):

$$v=\frac{c}{n}, \quad \lambda_n=\frac{\lambda_0}{n}, \quad \alpha+\rho+\tau=1, \quad n_1\sin\theta_1=n_2\sin\theta_2, \quad \sin\theta_c=\frac{n_2}{n_1}$$

$$d=t\frac{\sin(\theta_1-\theta_2)}{\cos\theta_2}, \quad \Phi_v=4\pi I_v, \quad E_v=\frac{\Phi_v}{A}=\frac{I_v\cos\phi}{r^2}$$

Angles $\theta$ are from the normal; $1\text{ fc}\approx10.764\text{ lx}$.

![[phys2-optics-01-refraction-tir-photometry.webp|420]]
*Refraction, TIR ($n_1=1.52\to n_2=1.00$), and point-source photometry geometry. Source pack, §1.2 to §1.3.*

**Mirrors, lenses, and instruments** (real is positive; $N=25\text{ cm}$):

$$\frac{1}{s}+\frac{1}{s'}=\frac{1}{f}, \quad m=-\frac{s'}{s}, \quad f_{\text{mirror}}=\frac{R}{2}, \quad P=\frac{1}{f\text{ (m)}}, \quad \frac{1}{f}=\left(\frac{n_{\text{lens}}}{n_{\text{med}}}-1\right)\left(\frac{1}{R_1}-\frac{1}{R_2}\right)$$

Concave mirror/convex lens: $f>0$; convex mirror/concave lens: $f<0$; biconvex lens: $R_1>0$, $R_2<0$. Magnifier $M=N/f$ (relaxed) or $N/f+1$; microscope $M\approx-LN/(f_o f_e)$; telescope $M=-f_o/f_e$.

![[phys2-optics-02-mirrors-lenses-ray-diagrams.webp|420]]
*Ray diagrams for concave mirror ($f=20\text{ cm}$, $s=30\text{ cm}$) and converging thin lens. Source pack, §2.1 to §2.2.*

**Physical optics:**

- Double slit/grating (bright): $d\sin\theta=m\lambda$, $\Delta y=\lambda L/d$, $I=4I_0\cos^2(\Delta\phi/2)$.
- Thin film: 0 or 2 hard reflections give bright $2n_f t=m\lambda_0$, dark $(m+\frac{1}{2})\lambda_0$; 1 hard reflection swaps them. Anti-reflective minimum ($n_{\text{air}}<n_f<n_{\text{glass}}$): $t_{\min}=\lambda_0/(4n_f)$.
- Single slit (dark, $m\ne0$): $a\sin\theta=m\lambda$ ($W_{\text{central}}=2\lambda L/a$); Rayleigh: $\theta_{\min}=1.22\lambda/D$ (rad).
- Polarization: $I_1=\frac{1}{2}I_0$; Malus $I=I_1\cos^2\theta$; Brewster $\tan\theta_p=n_2/n_1$.

![[phys2-optics-03-interference-diffraction-polarization.webp|420]]
*Double-slit fringes with single-slit envelope ($d=4a$) and Malus's law curve. Source pack, §3.1 to §3.4.*

**Special relativity** ($\beta=v/c$, $m_e c^2=0.5110\text{ MeV}$, $\gamma(0.6c)=1.25$, $\gamma(0.8c)=5/3$):

$$\gamma=\frac{1}{\sqrt{1-\beta^2}}, \quad \Delta t=\gamma\Delta t_0, \quad L=\frac{L_0}{\gamma}, \quad u_x=\frac{u_x'+v}{1+u_x'v/c^2}$$

$$p=\gamma mv, \quad E=\gamma mc^2, \quad E_0=mc^2, \quad K=(\gamma-1)mc^2, \quad E^2=(pc)^2+(mc^2)^2$$

![[phys2-optics-04-special-relativity-gamma-energy.webp|420]]
*Lorentz factor $\gamma(\beta)$ asymptote and relativistic versus classical kinetic energy. Source pack, §4.1 to §4.3.*

**Quantum and nuclear physics** ($h=6.626\times10^{-34}\text{ J}\cdot\text{s}$, $\hbar=1.055\times10^{-34}\text{ J}\cdot\text{s}$, $hc=1239.84\text{ eV}\cdot\text{nm}$, $1\text{ eV}=1.6022\times10^{-19}\text{ J}$):

- Blackbody/photons: $I=\sigma T^4$ ($\sigma=5.67\times10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$), $\lambda_{\max}T=2.898\times10^{-3}\text{ m}\cdot\text{K}$, $E=hf=hc/\lambda$.
- Photoelectric: $K_{\max}=hf-\phi=eV_0$, $f_0=\phi/h$, $\lambda_0=hc/\phi$.
- Compton/matter waves/uncertainty: $\Delta\lambda=(2.426\text{ pm})(1-\cos\theta)$, $\lambda=h/p$, $\Delta x,\Delta p_x\ge\hbar/2$.
- Bohr/decay: $E_n=-13.6\text{ eV}/n^2$, $1/\lambda=R_H(1/n_f^2-1/n_i^2)$ ($R_H=1.097\times10^7\text{ m}^{-1}$), $N=N_0 e^{-\lambda_{\text{dec}}t}=N_0(1/2)^{t/T_{1/2}}$, $T_{1/2}=\ln2/\lambda_{\text{dec}}$, $1\text{ Ci}=3.7\times10^{10}\text{ Bq}$.

![[phys2-optics-05-quantum-photoelectric-decay.webp|420]]
*Photoelectric $K_{\max}(f)$ lines (Na, Al) and exponential decay across four half-lives. Source pack, §5.1 to §5.4.*

## 3. Worked answers

**1. Refraction, slab shift, and TIR.** Light ($\lambda_0=589\text{ nm}$) in air hits $15.0\text{ mm}$ glass ($n=1.52$) at $\theta_1=40.0^\circ$; find $\theta_2$, $v$, $\lambda_n$, $d$, and $\theta_c$ into water ($1.333$).

- $\sin\theta_2=(1.000\sin40.0^\circ)/1.52=0.4229 \implies \boxed{\theta_2=25.02^\circ}$
- $v=(2.998\times10^8\text{ m/s})/1.52=\boxed{1.972\times10^8\text{ m/s}}$
- $\lambda_n=589\text{ nm}/1.52=\boxed{387.5\text{ nm}}$
- $d=(15.0\text{ mm})\sin(40.0^\circ-25.02^\circ)/\cos25.02^\circ=\boxed{4.28\text{ mm}}$
- $\theta_c=\arcsin(1.333/1.52)=\boxed{61.28^\circ}$

**2. Optical balance and photometry.** Filter: $\tau=0.80$, $\rho=0.10$. Isotropic $150\text{ cd}$ lamp at $h=2.0\text{ m}$ above a bench; find $\alpha$, $\Phi_v$, $E_{v,0}$, and $E_{v,P}$ at $x=1.5\text{ m}$.

- $\alpha=1-0.80-0.10=\boxed{0.10\ (10\%)}$
- $\Phi_v=4\pi(150\text{ cd})=\boxed{1885.0\text{ lm}}$
- $E_{v,0}=150\text{ cd}/(2.0\text{ m})^2=\boxed{37.50\text{ lx}}$
- $r=\sqrt{2.0^2+1.5^2}=2.50\text{ m}$, $\cos\phi=2.0/2.50=0.80$
- $E_{v,P}=(150\text{ cd})(0.80)/(2.50\text{ m})^2=\boxed{19.20\text{ lx}}$

**3. Biconvex lens ($n=1.50$, $|R_1|=|R_2|=20.0\text{ cm}$).** Find $f$, $P$ in air ($1.00$) and water ($1.333$); find $s'$, $m$ in air at $s=30.0\text{ cm}$.

- $1/f_{\text{air}}=(1.50-1)(1/20.0-1/(-20.0))=0.0500\text{ cm}^{-1} \implies \boxed{f_{\text{air}}=+20.00\text{ cm}}$, $\boxed{P_{\text{air}}=+5.00\text{ D}}$
- $1/f_{\text{water}}=(1.50/1.333-1)(0.1000\text{ cm}^{-1})=0.01253\text{ cm}^{-1} \implies \boxed{f_{\text{water}}=+79.82\text{ cm}}$, $\boxed{P_{\text{water}}=+1.25\text{ D}}$
- $1/s'=1/20.00-1/30.0=1/60.00\text{ cm}^{-1} \implies \boxed{s'=+60.00\text{ cm}}$, $\boxed{m=-2.00}$

**4. Double slit and coating.** $\lambda=632.8\text{ nm}$, $d=0.25\text{ mm}$, $L=2.00\text{ m}$; find $\Delta y$, $y_{3,\text{bright}}$, $y_{2\text{nd dark}}$. Minimum $\text{MgF}_2$ ($n_f=1.38$) on glass ($1.52$) for $\lambda_0=550\text{ nm}$.

- $\Delta y=(632.8\times10^{-9}\text{ m})(2.00\text{ m})/(0.25\times10^{-3}\text{ m})=\boxed{5.062\text{ mm}}$
- $y_{3,\text{bright}}=3(5.062\text{ mm})=\boxed{15.19\text{ mm}}$, $y_{2\text{nd dark}}=1.5(5.062\text{ mm})=\boxed{7.59\text{ mm}}$
- Two hard reflections: $t_{\min}=550\text{ nm}/(4\times1.38)=\boxed{99.6\text{ nm}}$

**5. Special relativity.** Electron ($E_0=0.5110\text{ MeV}$) at $v=0.80c$; find $\gamma$, $E$, $K$, $p$, and rest energy of $1.00\text{ g}$.

- $\gamma=1/\sqrt{1-0.80^2}=\boxed{1.667}$
- $E=(1.6667)(0.5110\text{ MeV})=\boxed{0.8517\text{ MeV}}$, $K=(0.6667)(0.5110\text{ MeV})=\boxed{0.3407\text{ MeV}}$
- $p=(1.6667)(9.109\times10^{-31}\text{ kg})(0.80\times2.998\times10^8\text{ m/s})=\boxed{3.641\times10^{-22}\text{ kg}\cdot\text{m/s}}$
- $E_{1\text{g}}=(1.00\times10^{-3}\text{ kg})(2.9979\times10^8\text{ m/s})^2=\boxed{8.988\times10^{13}\text{ J}=24.97\text{ GWh}}$

**6. Photoelectric, Bohr H, and Co-60.** UV ($\lambda=250.0\text{ nm}$) on Na ($\phi=2.30\text{ eV}$): find $E$, $K_{\max}$, $V_0$, $\lambda_0$. H ($n=3\to2$): $\Delta E$, $\lambda$. Co-60 ($T_{1/2}=5.27\text{ yr}$, $A_0=400\text{ GBq}$): $\lambda_{\text{dec}}$, $A(15.81\text{ yr})$, $t_{10\%}$.

- $E=1239.84/250.0=\boxed{4.959\text{ eV}}$, $K_{\max}=4.959-2.30=\boxed{2.659\text{ eV}}$, $\boxed{V_0=2.659\text{ V}}$
- $\lambda_0=1239.84/2.30=\boxed{539.1\text{ nm}}$
- $\Delta E=13.6\text{ eV}(1/4-1/9)=\boxed{1.889\text{ eV}}$, $\lambda=1239.84/1.889=\boxed{656.4\text{ nm}}$
- $\lambda_{\text{dec}}=\ln2/5.27\text{ yr}=\boxed{0.1315\text{ yr}^{-1}}$, $A(3T_{1/2})=400/2^3=\boxed{50.0\text{ GBq}}$
- $t_{10\%}=\ln10/0.1315\text{ yr}^{-1}=\boxed{17.51\text{ yr}}$

## 4. Traps

- **Surface vs. normal angle:** Snell's law uses angles from the normal; $30^\circ$ from the glass face means $\theta_1=60^\circ$.
- **Boundary frequency:** $f$ stays fixed across media; only $v=c/n$ and $\lambda_n=\lambda_0/n$ change.
- **Photometry:** $E_v$ is lx ($\text{lm/m}^2$), $I_v$ is cd, $L_v$ is $\text{cd/m}^2$; isotropic $1\text{ cd}$ emits $4\pi\text{ lm}$; keep $\cos\phi$ off-axis.
- **Lensmaker and diopters:** Biconvex lenses use $R_1=+R$, $R_2=-R$ (so $2/R$, not $0$). $P=1/f$ requires $f$ in meters ($20\text{ cm}$ is $+5.0\text{ D}$).
- **Slit formulas:** Single-slit $a\sin\theta=m\lambda$ ($m\ne0$) gives dark fringes; double-slit/grating $d\sin\theta=m\lambda$ gives bright fringes.
- **Thin films and polarizers:** Count hard reflections first; cut unpolarized light by $1/2$ before applying Malus's $\cos^2\theta$.
- **Relativity and quantum:** Space warping belongs to general relativity, not special relativity. Classical $\frac{1}{2}mv^2$ misses more than half of $K$ at $0.80c$. If $hf<\phi$, higher intensity ejects zero electrons. Gamma rays are non-material photons, not charged particles.
