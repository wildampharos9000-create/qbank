# Page checks that involve numbers. Theory page; only 3375 (SAE grades) needs a comparison.
# SAE kinematic viscosity at 100 degC, cSt (min, max).
# Engine grades SAE J300 (Anton Paar wiki); gear grade SAE 80 per SAE J306 (Petro-Canada Lube Source Handbook).
grades = {
    "A SAE 30": (9.3, 12.5),
    "B SAE 50": (16.3, 21.9),
    "C SAE 80 (gear, J306)": (8.5, 11.0),
    "D SAE 40": (12.5, 16.3),
}
best = max(grades, key=lambda k: grades[k][0])
for k, (lo, hi) in grades.items():
    print(f"3375 {k}: {lo} to {hi} cSt at 100 C")
print("3375 most viscous at 100 C:", best)
# 120: unit context only (6000 ft/min and 12000 ft/min in m/s)
for v in (6000, 12000):
    print(f"120 {v} ft/min = {v*0.3048/60:.1f} m/s")
