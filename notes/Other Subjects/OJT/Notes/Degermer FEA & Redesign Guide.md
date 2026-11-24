---
area: Other Subjects
subject: OJT
type: note
---

# Degermer Assembly — FEA & Redesign Guide
### PHilMech Compact Corn Mill (Engine-driven, 20 hp model)

> **Purpose.** Check the structural integrity of each degermer part, redesign each for improvement, and *prove* the redesign keeps or beats the original integrity — using SOLIDWORKS Simulation. You don't have measured loads, so Section 3 derives defensible loads from the machine's real specs and the CAD model.
>
> **Sources.** Specs from the PHilMech *Compact Corn Mill — Engine-driven Model, An Operator's Manual* (2021, ISBN 978-971-9947-28-8). Geometry from your SOLIDWORKS exploded views (below).

---

## 1. Machine specifications (from the manual)

| Parameter | Value | Use in FEA |
|---|---|---|
| Prime mover | 20 hp (14.9 kW) water-cooled horizontal diesel engine | Sets the torque ceiling |
| Engine operating speed | ~1800 rpm (+50) | Drives shaft-speed / torque calc |
| Milling capacity | 240–260 kg/hr | — |
| Degermer input capacity | 300–350 kg/hr | Grain mass-flow (impact load) |
| Degerming efficiency | 81.2–94.0 % | — |
| Degermer outlet gate | set at 2.5 cm | Defines grain bed / discharge |
| Drive type | V-belt + pulley combinations, with degermer transmission lever | Belt side-load on shaft |
| Degermer consumables | **V-belt, hexagonal screen, pillow-block bearing** | Identifies critical/worn parts |

> ⚠️ **Two numbers the manual does NOT give — you must measure them:**
> 1. **Degermer shaft speed `N_d`** — the engine runs at 1800 rpm but the degermer runs through its own pulley ratio. Measure pulley diameters (or use a tachometer) to get `N_d`.
> 2. **Power share `P_d`** — the 20 hp is shared by the pre-cleaner, elevator, degermer, rotary mill, sorter and blower. The degermer takes only a fraction. Estimate it (Section 3.2) or measure it.

---

## 2. The degermer parts (from your CAD)

![[Pasted image 20260618100526.png]]
![[Pasted image 20260618100513.png]]

| # | Part (CAD) | Function | Dominant load | Likely failure mode |
|---|---|---|---|---|
| 1 | **Drive shaft** (stepped, keyed end) | Carries torque + the rotor | Torsion + rotating bending (belt pull, rotor weight) | Fatigue at keyway / shoulder steps |
| 2 | **Abrasive rotor / roller** | Abrades & impacts kernels to strip germ/hull/tip cap | Centrifugal (spin) + transmitted torque | Hoop/root cracking; wear |
| 3 | **Hexagonal screen** (consumable) | Retains kernels, passes germ & bran | Grain-bed pressure + abrasion | Tearing at perforations; wear-through |
| 4 | **Housing / casing** (drum + feet + discharge chute) | Encloses process, mounts screen, routes product | Internal pressure, bolt loads, self-weight, vibration | Cracking at bolt bosses; resonance |
| 5 | **Feed hopper / inlet chute** | Guides corn into the drum | Material weight, mild impact | Local denting (low stress) |
| 6 | **Bearing-support plate + V-trough bracket** | Locates pillow-block bearings; channels discharge | Bearing reaction forces, bolt preload | Yield at bolt holes; plate deflection (misalignment) |
| 7 | **Pillow-block bearings** (consumable) | Support shaft | Radial bearing reaction | Wear (replace, not redesign) |
| 8 | **Adjustable outlet gate** (+ springs) | Sets 2.5 cm discharge opening | Grain pressure, spring load | Low — function check |

> **Priority for redesign:** shaft, abrasive rotor, bearing-support plate, housing. These carry the highest and most *cyclic* loads. The hopper, gate and guards are low-stress — a quick check is enough. The screen and bearings are consumables (designed to wear), so treat them as wear/replacement items rather than strength redesigns.

---

## 3. Estimating the loads (with worked numbers)

FEA only returns the stress for the loads you input. Below, every load is derived from the manual + CAD, then protected with a service factor because the inputs are estimates.

### 3.1 What we know vs. what to measure

| Known (manual) | Measure from CAD / on the machine |
|---|---|
| Engine 14.9 kW @ 1800 rpm | Degermer shaft speed `N_d` (pulley ratio) |
| Throughput 325 kg/hr (mid) | Rotor radius `r`, rotor mass `m` |
| V-belt drive | Driven-pulley diameter `D` |
| — | Shaft diameters, keyway size; part materials |

### 3.2 Torque — the governing load (Method A)

The engine sets the absolute torque ceiling; the degermer sees only its share.

```
Engine torque   T_eng = 9550 × P / N      = 9550 × 14.9 / 1800  ≈ 79 N·m   (total)
Degermer torque T_d   = 9550 × P_d / N_d
```

Worked example (assume degermer share `P_d` ≈ 35 % = 5.2 kW, and `N_d` ≈ 1800 rpm — **replace with measured values**):

```
T_d = 9550 × 5.2 / 1800 ≈ 27.6 N·m   (working)
T_design = T_d × SF = 27.6 × 2.0 ≈ 55 N·m
```

Power-share sensitivity (so you can bracket it until measured):

| Degermer share of 20 hp | P_d (kW) | T_d at 1800 rpm (N·m) |
|---|---|---|
| 25 % | 3.7 | 19.7 |
| 35 % (used here) | 5.2 | 27.6 |
| 50 % | 7.5 | 39.6 |

Tangential force at the rotor surface (drives beater/roller stress): `F_t = T_d / r`.
Example with `r` = 0.06 m → `F_t` = 27.6 / 0.06 ≈ **460 N** working, **920 N** with SF = 2.

### 3.3 Centrifugal / spin load (Method C)

```
ω = 2πN_d/60 = 2π×1800/60 ≈ 188.5 rad/s
```
- For the **drum/roller** (axisymmetric): apply a **rotational body load** in SOLIDWORKS (just enter `N_d` rpm) — it computes the hoop/spin stress automatically.
- For any **discrete protruding element** (mass `m` at radius `r`): `F_c = m ω² r`.
  Example: `m` = 0.2 kg at `r` = 0.06 m → `F_c` = 0.2 × 188.5² × 0.06 ≈ **426 N**.

### 3.4 Grain impact (Method D) — shown to be negligible here

```
ṁ = 325 kg/hr = 0.090 kg/s
tip speed v = ω·r = 188.5 × 0.06 ≈ 11.3 m/s
F_impact(avg) ≈ ṁ·v = 0.090 × 11.3 ≈ 1.0 N   → ×3 impact factor ≈ 3 N
```

> **Key finding:** at ~3 N, the grain impact force is *three orders of magnitude smaller* than the torque-derived (≈460 N) and centrifugal (≈426 N) loads. **So design to torque + centrifugal + belt side-load; the grain impact is not the driver.** This is exactly why the torque-limited approach is the right design basis — and it removes your biggest unknown.

### 3.5 Belt side-load on the shaft (Method B)

V-belt pull bends the shaft. `F_belt ≈ 1.5 × 2·T_d / D` (the 1.5 covers V-belt pretension).
Example with driven pulley `D` = 0.12 m → `F_belt` = 1.5 × 2 × 27.6 / 0.12 ≈ **690 N** working (**1380 N** with SF). Apply at the pulley seat; it sets the **bearing reactions**, which become the load on the **bearing-support plate** (Part 6).

### 3.6 Service & safety factors (how you cover the unknowns)

| | Definition | This machine (grain impact / moderate shock) |
|---|---|---|
| **Service factor (on load)** | multiplies estimated load *before* analysis | **2.0** (use 1.5–2.5 range) |
| **Factor of safety (from result)** | `FOS = S_y / σ_vonMises` | target **≥ 2.0** vs yield (≥ 2.5–3.0 for cast/brittle parts) |

### 3.7 Worked load summary (per the example assumptions)

| Quantity | Formula | Working | × SF (2.0) |
|---|---|---|---|
| Degermer torque | 9550·P_d/N_d | 27.6 N·m | 55 N·m |
| Tangential force @ rotor | T_d / r | 460 N | 920 N |
| Centrifugal (per element) | m ω² r | 426 N | — (apply as rpm body load) |
| Grain impact | ṁ·v ×3 | ~3 N | negligible |
| Belt side-load | 1.5·2T_d/D | 690 N | 1380 N |

### 3.8 Fill-in worksheet — measure these before you run

| Symbol | Quantity | Your value | Source |
|---|---|---|---|
| `N_d` | degermer shaft speed | ______ rpm | tachometer / pulley ratio |
| `P_d` | degermer power share | ______ kW | clamp meter / estimate |
| `r` | rotor outer radius | ______ m | CAD |
| `m` | mass of any protruding element | ______ kg | CAD Mass Properties |
| `D` | driven-pulley diameter | ______ m | measure |
| shaft Ø, keyway | critical section dims | ______ mm | CAD / caliper |
| materials | yield strength per part | ______ MPa | material cert |

---

## 4. SOLIDWORKS Simulation workflow (repeat per part)

1. **Tools → Add-Ins → SOLIDWORKS Simulation.**
2. **Isolate the part**; save a copy so the redesign never overwrites the original.
3. **Defeature** — suppress cosmetic fillets/holes/threads that don't carry load; *keep* fillets at stress risers (shoulders, roots, bolt bosses).
4. **New Study** — *Static* for stress/FOS; add *Frequency (modal)* for shaft/rotor/housing; add *Fatigue* for rotating parts.
5. **Apply material** (set yield strength — FOS is measured against it; steel E ≈ 210 GPa, ν = 0.29).
6. **Fixtures** — bolted faces = Fixed Geometry; bearing seats = restraint on the cylindrical face; don't over-constrain.
7. **Loads** — from §3.7: torque, `F_t`, *Centrifugal* (enter `N_d`), *Gravity*, belt side-load, bolt preload. Apply the **design load = estimate × SF**.
8. **Connections/contacts** — only if multiple bodies (bonded / no-penetration / bolt connectors).
9. **Mesh** — standard mesh + *Mesh Control* refinement at fillets/holes/roots; run a convergence check (§9).
10. **Run.**
11. **Post-process** — von Mises, **Factor of Safety** (yield), Displacement (URES), and natural frequencies for modal studies.
12. **Sanity-check & record** (§9–10). This is your **baseline**.

---

## 5. Part-by-part plan

**5.1 Drive shaft** — *Static + Frequency + Fatigue.* Fix the two pillow-block journals (radial), axial-locate one. Load: torque at keyway, belt side-load at pulley seat, rotor weight + centrifugal at rotor seat, gravity. **Watch:** von Mises & FOS at keyway/shoulders; first natural frequency well clear of running speed; fatigue life ≥ design cycles.
> Resonance: running freq = `N_d`/60 Hz (≈30 Hz at 1800 rpm). Keep the 1st mode ≥ ~25 % above it (≈ 37 Hz+).

**5.2 Abrasive rotor / roller** — *Static + Fatigue.* Fix the bore at the shaft key. Load: *Centrifugal* (rpm, usually dominant) + `F_t` at the working surface + gravity. **Watch:** hoop/root stress and FOS; fatigue at any weld/root.

**5.3 Hexagonal screen** (consumable) — *Static* on a representative patch. Fix at the clamp/flange edges. Load: grain-bed pressure `p ≈ ρ_bulk·g·h` (corn ρ_bulk ≈ 720 kg/m³) + local impact. **Watch:** stress at perforation ligaments; panel deflection. Treat primarily as a **wear** item.

**5.4 Housing / casing** — *Static + Frequency.* Fix at mounting feet. Load: internal grain pressure, bearing-plate bolt reactions, self-weight, vibration at running freq. **Watch:** bolt-boss & stiffener stress; panel deflection; 1st natural frequency vs running freq.

**5.5 Bearing-support plate + V-bracket** — *Static.* Fix at bolt-down face. Load: **bearing reaction from §3.5** on the bore, bolt preload, gravity. **Watch:** stress around bolt holes & bore; bore deflection (shaft misalignment risk).

**5.6 Feed hopper, outlet gate, guards** — *Static* quick check. Fix at fasteners. Load: contained-material weight, gravity, spring load on gate. **Watch:** deflection at sealing faces. Usually stiffness-driven, low stress.

**5.7 Fasteners & key** — model bolts as **Bolt connectors** (not solid geometry). Check the **key** for shear and crush against `T_design`: shear `τ = F/(b·L)`, crush `σ = F/(t·L)` where `F = 2T_design/d_shaft`. Usually a hand-calc cross-check.

---

## 6. Baseline ("before")

Run §4/§5 on the *unmodified* geometry and record, per part: max von Mises + location, min FOS + location, max displacement (URES), mass, 1st natural frequency, fatigue life. **Save the mesh settings** (global size, control sizes, element count) — the redesign must be meshed to the *same fidelity* or the comparison is biased.

---

## 7. Redesign while maintaining integrity

**Levers:**
- **Remove material where stress is low** (large blue regions on the FOS plot) → pockets, ribs-instead-of-solid, lighter sections.
- **Add fillets / material at hot spots** (beater root, shaft shoulders, bolt bosses) → biggest durability win.
- **Add ribs/stiffeners** to raise stiffness & natural frequency cheaply (housing panels, plate, frame).
- **Change section shape** (hollow shaft, box vs flat bar) for stiffness-to-weight.
- **Upgrade material** only if geometry can't get there.

**Tools:** *Topology Study* (mass-reduction target → optimized layout) and *Design Study* (set dims as variables, constraints = max stress / min FOS / max deflection, objective = minimize mass).

> 🔒 **Guardrail:** the redesign must still meet the **same** acceptance criteria — min FOS, max deflection, min natural frequency. "Improved" never means dropping below the safety target to save weight.

---

## 8. Before vs after comparison (the deliverable per part)

| Metric | Before | After | Better if | Verdict |
|---|---|---|---|---|
| Max von Mises (MPa) | | | lower / unchanged | |
| Min factor of safety | | | ≥ 2.0 | |
| Max displacement (mm) | | | lower / within limit | |
| Mass (kg) | | | lower (if goal) | |
| 1st natural freq (Hz) | | | ≥ ~1.25 × running freq | |
| Fatigue life (cycles) | | | ≥ design life | |

**Acceptance criteria (fix before starting):** min FOS ≥ 2.0; deflection small enough to protect bearing alignment and rotor-to-screen clearance; 1st mode ≥ ~25 % from running freq and harmonics; fatigue life ≥ service cycles.
**Report the win as % change**, e.g. "mass −18 %, peak stress −24 %, min FOS 1.8 → 2.6, 1st mode 41 → 55 Hz."

---

## 9. Verification (trust the result)

- **Mesh convergence** — refine the hotspot, re-run, repeat until peak stress changes < ~5 %. Use that converged mesh for *both* designs. Ignore single-element spikes at sharp corners (singularities → add a fillet).
- **Reaction-force check** — sum fixture reactions = applied loads + gravity. If they don't balance, a load/fixture is wrong.
- **Hand-calc cross-check** — shaft: `σ = 32M/(πd³)`, `τ = 16T/(πd³)`. FEA (away from concentrations) should land in the same ballpark; a 2× gap means a bad input.
- **Fixture realism** — over-constraining flatters both designs unequally; use the most realistic restraint.

---

## 10. Report structure (per part)

1. Part, function, material → 2. Load worksheet (§3.8) with assumptions & SF → 3. Study setup (fixtures, loads, contacts, mesh) → 4. Baseline results + plots → 5. Redesign description & rationale → 6. Redesign results (identical setup) → 7. Comparison table (§8) + % improvement → 8. Verification evidence.

---

## Appendix A — Formula sheet

| Quantity | Formula | Notes |
|---|---|---|
| Torque | `T = 9550·P/N` | P kW, N rpm, T N·m |
| Angular velocity | `ω = 2πN/60` | rad/s |
| Tangential force | `F_t = T/r` | at radius r |
| Centrifugal | `F_c = m ω² r` | m, r from CAD |
| Belt side-load | `F_belt ≈ 1.5·2T/D` | D = pulley dia |
| Bending stress (round) | `σ = 32M/(πd³)` | solid shaft dia d |
| Torsional shear (round) | `τ = 16T/(πd³)` | solid shaft dia d |
| Factor of safety | `FOS = S_y/σ_vM` | S_y = yield |
| Running frequency | `f = N/60` | Hz |
| Grain-bed pressure | `p ≈ ρ_bulk·g·h` | corn ρ_bulk ≈ 720 kg/m³ |

## Appendix B — Typical material properties (confirm against your stock)

| Material | Yield (MPa) | E (GPa) | Density (kg/m³) | Typical use here |
|---|---|---|---|---|
| Mild steel (A36/S275) | ~250 | 200–210 | 7850 | Shaft, housing, plate |
| Med-carbon (AISI 1045) | ~310–450 | 205 | 7850 | Shaft, rotor |
| Stainless 304 | ~215 | 193 | 8000 | Food-contact / screen |
| Grey cast iron (FG200) | ~150 (brittle) | 100–120 | 7200 | Housing (use higher FOS) |
| Aluminium 6061-T6 | ~275 | 69 | 2700 | Light covers |

> Use **von Mises** (ductile) for steels; **max-normal-stress** for brittle cast iron. These are nominal reference values for *setting up* a study — confirm yield against the actual material certificate before finalizing any FOS conclusion.

---
*Numbers in §3 are worked examples on stated assumptions (P_d ≈ 5.2 kW, N_d ≈ 1800 rpm, r ≈ 0.06 m, D ≈ 0.12 m). Replace them with your measured values from §3.8 and the calculations flow straight through.*
