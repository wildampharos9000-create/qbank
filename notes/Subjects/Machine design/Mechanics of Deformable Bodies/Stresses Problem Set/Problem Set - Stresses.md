# Problem Set: Stresses

Machine Design / Strength of Materials. 20 items covering simple stresses, thermal stress, thin-walled pressure vessels, torsion, flexural stress, combined stresses, principal stresses, stress concentration, and statically indeterminate axial members. Units are mixed SI and English as commonly found in board and coursework problems. Take $E_{steel} = 200\ \text{GPa}$, $G_{steel} = 80\ \text{GPa}$, $\alpha_{steel} = 11.7\times10^{-6}\ /^\circ\text{C}$ unless otherwise stated.

---

## 1. Axial normal stress

A steel rod 25 mm in diameter carries an axial tensile load of 40 kN. Determine the normal stress in the rod.

![[item01_axial_rod.svg]]

**Solution.** Normal stress under axial load is $P/A$, with $A$ the cross-sectional area normal to the load line. This is exact for a prismatic bar loaded through its centroidal axis (Saint-Venant's principle sets aside the region near the load application).

$$A = \frac{\pi}{4}(0.025\ \text{m})^2 = 4.909\times10^{-4}\ \text{m}^2$$

$$\sigma = \frac{P}{A} = \frac{40\,000\ \text{N}}{4.909\times10^{-4}\ \text{m}^2} = \boxed{81.5\ \text{MPa}}$$

---

## 2. Shear stress in a pin, double shear

A clevis joint transmits a total load of 30 kN through a 20 mm diameter pin in double shear. Determine the shear stress in the pin.

![[item02_double_shear_pin.svg]]

**Solution.** In double shear the load is carried across two cross-sectional planes of the pin, so the resisting area is twice the pin's cross-section. This treats the shear stress as uniform over the section, an approximation adequate for design purposes though the true distribution is not uniform.

$$A = \frac{\pi}{4}(0.020\ \text{m})^2 = 3.142\times10^{-4}\ \text{m}^2$$

$$\tau = \frac{P}{2A} = \frac{30\,000}{2(3.142\times10^{-4})} = \boxed{47.7\ \text{MPa}}$$

---

## 3. Bearing stress at a pin connection

For the pin of Item 2, the main plate through which the full 30 kN passes has a thickness of 15 mm. Determine the bearing stress between the pin and the plate.

![[item03_bearing_stress.svg]]

**Solution.** Bearing stress is computed on the projected area of contact, the pin diameter times the plate thickness, not on the curved contact surface.

$$A_b = d \cdot t = (0.020)(0.015) = 3.0\times10^{-4}\ \text{m}^2$$

$$\sigma_b = \frac{P}{A_b} = \frac{30\,000}{3.0\times10^{-4}} = \boxed{100\ \text{MPa}}$$

---

## 4. Elongation of an axially loaded bar

A steel bar of square cross-section, 20 mm × 20 mm, 3 m long, carries an axial tensile load of 60 kN. Determine the elongation.

![[item04_elongation.svg]]

**Solution.** For a prismatic bar within the elastic range,

$$\delta = \frac{PL}{AE}$$

which follows directly from $\sigma = P/A$ and Hooke's law $\sigma = E\varepsilon$ with $\varepsilon = \delta/L$.

$$A = (0.020)(0.020) = 4.0\times10^{-4}\ \text{m}^2, \qquad \sigma = \frac{60\,000}{4.0\times10^{-4}} = 150\ \text{MPa}$$

$$\varepsilon = \frac{\sigma}{E} = \frac{150\times10^6}{200\times10^9} = 7.5\times10^{-4}$$

$$\delta = \varepsilon L = (7.5\times10^{-4})(3\ \text{m}) = \boxed{2.25\ \text{mm}}$$

---

## 5. Lateral strain and Poisson's ratio

For the bar of Item 4, with Poisson's ratio $\nu = 0.30$, determine the change in the 20 mm cross-sectional dimension.

![[item05_poisson.svg]]

**Solution.** Axial extension is accompanied by lateral contraction,

$$\varepsilon_{lateral} = -\nu\,\varepsilon_{axial}$$

This is a material constant relating the two strains within the elastic range and does not depend on the loading history for a linear elastic, isotropic material.

$$\varepsilon_{lateral} = -(0.30)(7.5\times10^{-4}) = -2.25\times10^{-4}$$

$$\Delta w = \varepsilon_{lateral} \times 20\ \text{mm} = \boxed{-0.0045\ \text{mm}}\ \text{(a contraction of } 4.5\ \mu\text{m)}$$

---

## 6. Thermal stress in a restrained rod

A steel rod is rigidly fixed at both ends at 20 °C. The temperature rises to 80 °C. Determine the stress induced in the rod.

![[item06_thermal_stress.svg]]

**Solution.** A restrained member cannot undergo the free thermal expansion $\delta_T = \alpha L \Delta T$, so the supports develop a force that produces an equal and opposite mechanical strain. Setting the mechanical strain equal to the thermal strain gives $\sigma = E\alpha\Delta T$ directly, independent of the rod's length or cross-section, since both cancel.

$$\Delta T = 80 - 20 = 60^\circ\text{C}$$

$$\sigma = E\alpha\Delta T = (200\times10^9)(11.7\times10^{-6})(60) = \boxed{140.4\ \text{MPa, compressive}}$$

The rod is prevented from expanding, so the induced stress is compressive.

---

## 7. Hoop stress in a thin-walled cylindrical vessel

A cylindrical pressure vessel has an inner diameter of 1.2 m and a wall thickness of 12 mm, and carries an internal pressure of 1.5 MPa. Determine the hoop (circumferential) stress. Confirm the thin-wall assumption applies.

![[item07_hoop_stress.svg]]

**Solution.** The thin-wall formulas apply when $D/t$ exceeds about 10; here $D/t = 1200/12 = 100$, well within range. Hoop stress follows from equilibrium of half the vessel split along its axis, where the internal pressure acting on the projected area is balanced by the hoop stress acting on the two wall sections.

$$\sigma_h = \frac{pD}{2t} = \frac{(1.5\times10^6)(1.2)}{2(0.012)} = \boxed{75.0\ \text{MPa}}$$

---

## 8. Longitudinal stress in the same vessel

For the vessel of Item 7, determine the longitudinal (axial) stress.

![[item08_longitudinal_stress.svg]]

**Solution.** Longitudinal stress follows from equilibrium of a transverse cut across the vessel, where the pressure acting on the circular end area is balanced by the longitudinal stress acting on the thin annular wall section. This gives a value exactly half the hoop stress for the same $p$, $D$, and $t$.

$$\sigma_l = \frac{pD}{4t} = \frac{(1.5\times10^6)(1.2)}{4(0.012)} = \boxed{37.5\ \text{MPa}}$$

---

## 9. Stress in a thin-walled spherical vessel

A spherical tank of 2 m diameter and 10 mm wall thickness carries an internal pressure of 2 MPa. Determine the wall stress.

![[item09_sphere.svg]]

**Solution.** By symmetry, a spherical shell develops the same membrane stress in every direction in the wall, equal to the longitudinal stress form of the cylindrical case.

$$\sigma = \frac{pD}{4t} = \frac{(2\times10^6)(2)}{4(0.010)} = \boxed{100\ \text{MPa}}$$

---

## 10. Torsional shear stress, solid shaft

A solid steel shaft 50 mm in diameter transmits a torque of 2 kN·m. Determine the maximum shear stress.

![[item10_solid_shaft.svg]]

**Solution.** For a circular shaft in the elastic range, shear stress varies linearly with radius from zero at the center to a maximum at the outer fiber,

$$\tau = \frac{Tr}{J} = \frac{16T}{\pi d^3} \quad \text{(solid section)}$$

$$\tau = \frac{16(2000)}{\pi(0.05)^3} = \boxed{81.5\ \text{MPa}}$$

---

## 11. Torsional shear stress, hollow shaft

A hollow shaft has outer diameter 60 mm, inner diameter 40 mm, and transmits a torque of 3 kN·m. Determine the maximum shear stress.

![[item11_hollow_shaft.svg]]

**Solution.** The same linear stress distribution applies, referenced to the polar moment of inertia of the annular section, $J = \frac{\pi}{32}(d_o^4 - d_i^4)$, with the maximum occurring at the outer radius.

$$\tau_{max} = \frac{16Td_o}{\pi(d_o^4 - d_i^4)} = \frac{16(3000)(0.06)}{\pi\left[(0.06)^4 - (0.04)^4\right]} = \boxed{88.2\ \text{MPa}}$$

---

## 12. Shaft sizing for power transmission

A shaft transmits 75 kW at 300 rpm. The allowable shear stress is 50 MPa. Determine the required torque and the minimum shaft diameter.

![[item12_power_shaft.svg]]

**Solution.** Power, torque, and angular speed are related by $P = T\omega$, with $\omega$ in rad/s. Once the torque is known, the diameter follows from the same torsion formula solved for $d$, sized so the actual shear stress does not exceed the allowable value.

$$\omega = \frac{2\pi N}{60} = \frac{2\pi(300)}{60} = 31.42\ \text{rad/s}$$

$$T = \frac{P}{\omega} = \frac{75\,000}{31.42} = \boxed{2387\ \text{N}\cdot\text{m}}$$

$$d^3 = \frac{16T}{\pi\tau_{allow}} = \frac{16(2387)}{\pi(50\times10^6)} = 2.432\times10^{-4}\ \text{m}^3$$

$$d = \boxed{62.4\ \text{mm}}\ \text{, round up to a standard size (65 mm) in practice}$$

---

## 13. Flexural stress in a simply supported beam

A simply supported beam, span 4 m, carries a central point load of 20 kN. The rectangular cross-section is 150 mm wide by 300 mm deep. Determine the maximum bending stress.

![[item13_beam.svg]]

**Solution.** The maximum moment for a center-loaded simple span is $M = PL/4$. Bending stress follows the flexure formula $\sigma = Mc/I$, valid for a linear elastic material where plane sections remain plane, with $c$ measured from the neutral axis to the extreme fiber.

$$M = \frac{PL}{4} = \frac{(20\,000)(4)}{4} = 20\,000\ \text{N}\cdot\text{m}$$

$$I = \frac{bh^3}{12} = \frac{(0.15)(0.30)^3}{12} = 3.375\times10^{-4}\ \text{m}^4, \qquad c = 0.15\ \text{m}$$

$$\sigma = \frac{Mc}{I} = \frac{(20\,000)(0.15)}{3.375\times10^{-4}} = \boxed{8.89\ \text{MPa}}$$

---

## 14. Combined axial load and bending, eccentric column load

A short rectangular column, 100 mm × 150 mm in section, carries a compressive load of 90 kN applied at an eccentricity of 25 mm along the 150 mm dimension. Determine the maximum and minimum stress on the section.

![[item14_eccentric_column.svg]]

**Solution.** An eccentric axial load is statically equivalent to a centroidal axial load plus a bending moment $M = Pe$. The two stress components superpose linearly, since both come from a linear elastic analysis on the same section.

$$A = (0.10)(0.15) = 0.015\ \text{m}^2, \qquad \sigma_{axial} = \frac{90\,000}{0.015} = 6.00\ \text{MPa (compressive)}$$

$$I = \frac{(0.10)(0.15)^3}{12} = 2.8125\times10^{-5}\ \text{m}^4, \qquad c = 0.075\ \text{m}$$

$$M = Pe = (90\,000)(0.025) = 2250\ \text{N}\cdot\text{m}$$

$$\sigma_{bending} = \frac{Mc}{I} = \frac{(2250)(0.075)}{2.8125\times10^{-5}} = 6.00\ \text{MPa}$$

$$\sigma_{max} = 6.00 + 6.00 = \boxed{12.0\ \text{MPa, compressive}}$$

$$\sigma_{min} = 6.00 - 6.00 = \boxed{0}$$

The far edge lands exactly at zero stress, which places this eccentricity at the edge of the section's kern. A slightly larger eccentricity would put the far edge into tension.

---

## 15. Combined bending and torsion, ASME shaft code

A solid shaft carries a steady bending moment of 800 N·m and a steady torque of 1200 N·m, with minor shock, so the ASME code shock and fatigue factors are $C_m = 1.5$ and $C_t = 1.0$. The allowable shear stress is 40 MPa. Determine the required shaft diameter.

![[item15_combined_bending_torsion.svg]]

**Solution.** The ASME code accounts for combined bending and torsion, together with shock and fatigue effects, through an equivalent torque

$$T_e = \sqrt{(C_m M)^2 + (C_t T)^2}$$

The shock and fatigue factors $C_m$ and $C_t$ are code conventions calibrated to service conditions, not derived quantities, and must be selected to match the stated loading before the formula is applied.

$$T_e = \sqrt{(1.5 \times 800)^2 + (1.0 \times 1200)^2} = \sqrt{1200^2 + 1200^2} = 1200\sqrt{2} = 1697\ \text{N}\cdot\text{m}$$

$$d^3 = \frac{16T_e}{\pi\tau_{allow}} = \frac{16(1697)}{\pi(40\times10^6)} = 2.161\times10^{-4}\ \text{m}^3$$

$$d = \boxed{60.0\ \text{mm}}$$

---

## 16. Principal stresses from a plane stress state

At a point in a loaded member, $\sigma_x = 80$ MPa (tension), $\sigma_y = -30$ MPa (compression), $\tau_{xy} = 40$ MPa. Determine the principal stresses.

![[item16_stress_element.svg]]

**Solution.** Any plane stress state can be resolved into principal stresses, the normal stresses on the pair of orthogonal planes where shear stress vanishes. Mohr's circle gives these directly from its center and radius.

$$\sigma_{avg} = \frac{\sigma_x + \sigma_y}{2} = \frac{80 - 30}{2} = 25\ \text{MPa}$$

$$R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sqrt{\left(\frac{80+30}{2}\right)^2 + 40^2} = \sqrt{55^2 + 40^2} = 68.0\ \text{MPa}$$

$$\sigma_1 = \sigma_{avg} + R = \boxed{93.0\ \text{MPa}}, \qquad \sigma_2 = \sigma_{avg} - R = \boxed{-43.0\ \text{MPa}}$$

---

## 17. Maximum in-plane shear stress and its orientation

At a point in a loaded member, $\sigma_x = 50$ MPa, $\sigma_y = 20$ MPa, $\tau_{xy} = -30$ MPa. Determine the maximum in-plane shear stress and the orientation of the plane on which it acts, measured from the x-axis.

![[item17_stress_element.svg]]

**Solution.** On Mohr's circle, the maximum shear stress equals the circle's radius, and it acts on planes rotated 45° from the principal planes.

$$\sigma_{avg} = \frac{50 + 20}{2} = 35\ \text{MPa}$$

$$R = \sqrt{\left(\frac{50-20}{2}\right)^2 + (-30)^2} = \sqrt{15^2 + 30^2} = \boxed{33.5\ \text{MPa} = \tau_{max}}$$

The principal plane orientation is

$$\theta_p = \frac{1}{2}\arctan\!\left(\frac{2\tau_{xy}}{\sigma_x - \sigma_y}\right) = \frac{1}{2}\arctan\!\left(\frac{-60}{30}\right) = -31.7^\circ$$

The maximum shear plane lies 45° from this:

$$\theta_s = -31.7^\circ + 45^\circ = \boxed{13.3^\circ}$$

---

## 18. Factor of safety by the maximum shear stress theory

At a critical point in a ductile machine part, the stress state is $\sigma_x = 100$ MPa, $\sigma_y = 0$, $\tau_{xy} = 50$ MPa. The material yield strength is $S_y = 250$ MPa. Using the maximum shear stress (Tresca) theory, determine the factor of safety.

![[item18_stress_element.svg]]

**Solution.** The Tresca theory predicts yielding when the maximum shear stress in the part reaches the maximum shear stress at yield in a simple tension test, $S_y/2$. The factor of safety is the ratio of the two.

$$\sigma_{avg} = 50\ \text{MPa}, \qquad R = \sqrt{50^2 + 50^2} = 70.7\ \text{MPa}$$

$$\sigma_1 = 120.7\ \text{MPa}, \qquad \sigma_2 = -20.7\ \text{MPa} \quad (\sigma_3 = 0,\ \text{the free surface})$$

The absolute maximum shear stress considers all three principal stresses, not just the in-plane pair:

$$\tau_{max} = \frac{\max\big(|\sigma_1-\sigma_2|,\ |\sigma_1-\sigma_3|,\ |\sigma_2-\sigma_3|\big)}{2} = \frac{|120.7-(-20.7)|}{2} = 70.7\ \text{MPa}$$

$$FS = \frac{S_y}{2\tau_{max}} = \frac{250}{2(70.7)} = \boxed{1.77}$$

---

## 19. Stress concentration at a hole in a flat plate

A flat plate 100 mm wide and 10 mm thick has a central transverse hole 20 mm in diameter, and carries an axial tensile load of 40 kN. The stress concentration factor for this geometry is $K_t = 2.1$. Determine the maximum stress at the edge of the hole.

![[item19_plate_with_hole.svg]]

**Solution.** The stress concentration factor is an empirical multiplier obtained from charts or photoelastic data for a given geometric ratio, here $d/w = 0.2$, applied to the nominal stress computed on the net section. It is not a derived quantity, so the correct chart and the correct reference area (net section, in this convention) must both be checked before use.

$$A_{net} = (w-d)t = (0.100 - 0.020)(0.010) = 8.0\times10^{-4}\ \text{m}^2$$

$$\sigma_{nom} = \frac{P}{A_{net}} = \frac{40\,000}{8.0\times10^{-4}} = 50.0\ \text{MPa}$$

$$\sigma_{max} = K_t\,\sigma_{nom} = 2.1 \times 50.0 = \boxed{105\ \text{MPa}}$$

---

## 20. Statically indeterminate axial members, parallel rods

A steel rod ($E_s = 200$ GPa) and a copper rod ($E_c = 120$ GPa), each of length 1 m and cross-sectional area 300 mm², are connected between the same pair of rigid end plates so that both rods elongate equally. A total axial load of 60 kN is applied to the assembly. Determine the stress in each rod.

![[item20_parallel_rods.svg]]

**Solution.** Statics alone ($P_s + P_c = P$) is insufficient with two unknown forces, so this is statically indeterminate to the first degree. The needed second equation is compatibility: since both rods span between the same rigid plates and have equal length, they undergo the same elongation, so $\varepsilon_s = \varepsilon_c$, which gives $\sigma_s/E_s = \sigma_c/E_c$.

Combining with equilibrium, and noting $A_s = A_c = A$ here:

$$\sigma_c A\left(1 + \frac{E_s}{E_c}\right) = P, \qquad \frac{E_s}{E_c} = \frac{200}{120} = 1.667$$

$$\sigma_c = \frac{60\,000}{(300\times10^{-6})(1 + 1.667)} = \boxed{75.0\ \text{MPa}}$$

$$\sigma_s = \sigma_c\left(\frac{E_s}{E_c}\right) = 75.0 \times 1.667 = \boxed{125.0\ \text{MPa}}$$

Check: $F_c = (75.0\times10^6)(300\times10^{-6}) = 22\,500\ \text{N}$, $F_s = (125.0\times10^6)(300\times10^{-6}) = 37\,500\ \text{N}$, sum $= 60\,000\ \text{N}$. The stiffer rod (steel) carries the larger share of the load, consistent with equal elongation forcing the higher-modulus material to develop the higher stress.
