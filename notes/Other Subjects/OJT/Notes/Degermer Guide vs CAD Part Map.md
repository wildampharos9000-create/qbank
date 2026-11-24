---
area: Other Subjects
subject: OJT
type: note
---

# Degermer Guide ↔ CAD Part Map (FOR SIMULATION folder)

Cross-check of the **FEA & Redesign Guide** (§2 part list) against the actual CAD in the **FOR SIMULATION** folder. Geometry confirmed from the exploded views (`100513`, `100526`, `100553`).

**Verdict:** The guide maps to the real machine — the physics framework (torque + centrifugal + belt side-load) is correct for this rotor. But it describes the degermer as **8 lumped concepts**, while the CAD is **14 separate bodies**, and three naming/scope mismatches need fixing before you run.

---

## Parts actually in FOR SIMULATION

`6006Z` · `Discharge hopper` · `Drum-housing` · `Feed hopper` (asm) · `Flange` · `Fluted screw` · `Gate` · `Gate 2` · `Hexagonal mesh casing` (asm) · `Link` · `MAIN BODY` · `Mesh casing` · `Plate` · `SLEEVE`

## Mapping table

| Guide § / part | CAD file(s) in FOR SIMULATION | Status |
|---|---|---|
| 1 — Drive shaft | **none** (SHAFT.SLDPRT only in DEGERMER ASSEMBLY) | ⚠️ **Missing** |
| 2 — Abrasive rotor / roller | `Fluted screw` | ✅ (rename: it's a fluted screw, not a beater) |
| 3 — Hexagonal screen | `Hexagonal mesh casing` + `Mesh casing` | ✅ (split in two) |
| 4 — Housing / casing | `Drum-housing` + `MAIN BODY` + `Discharge hopper` + `Flange` + `SLEEVE` | ✅ (split across 5 bodies) |
| 5 — Feed hopper | `Feed hopper` | ✅ |
| 6 — Bearing-support plate + V-trough | `Plate` (+ `MAIN BODY` as the V-trough) | ✅ |
| 7 — Pillow-block bearing | `6006Z` (deep-groove **ball** bearing) | ⚠️ Not a pillow block |
| 8 — Adjustable outlet gate | `Gate` + `Gate 2` + `Link` | ✅ (springs not in CAD) |

Not given their own row in the guide but present: `Flange`, `SLEEVE`, `Link` — minor connectors, low stress.

Dropped from FOR SIMULATION vs DEGERMER ASSEMBLY: `SHAFT`, `JIO`, `bilog na part`, `Part1-Copy` (last three look like scratch/superseded files; **SHAFT does not**).

---

## The 3 things to fix

**1. The drive shaft isn't in the simulation set.** §5.1 (shaft static + frequency + fatigue) is the guide's `#1` redesign priority, but `SHAFT.SLDPRT` lives only in the DEGERMER ASSEMBLY folder. Copy it into FOR SIMULATION (or confirm in SOLIDWORKS whether the assembly still references it / whether the shaft is keyed through the `Fluted screw`). Without it you can't run the most important study.

**2. "Abrasive rotor" is really a fluted screw → add axial thrust.** A screw/auger develops an **axial thrust** as it conveys grain, which the guide's load list (§3, §5.1) doesn't mention — it only has torsion + bending + centrifugal. Add an axial force at the shaft for the screw studies, or confirm it's reacted by a locating bearing.

**3. It's a ball bearing, not a pillow block.** The CAD uses a `6006Z` seated in the `Plate` bore, not a housed pillow block. Two consequences: in §5.1 restrain the **cylindrical bore where 6006Z sits** (not a pillow-block journal), and the 6006 bore gives you a free measured value — **shaft journal Ø = 30 mm** (6006 = 30 × 55 × 13 mm) for the §3.8 worksheet.

---

## Bottom line
Same machine, sound load model. Before running: add the **SHAFT** part, treat the rotor as a **fluted screw (with axial thrust)**, and model the bearing as a **6006 ball bearing in the plate bore (30 mm journal)**.
