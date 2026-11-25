# Card MD|Machine Elements Past Board|132: which option ranges (million psi) contain E of ordinary steel?
GPA_PER_MPSI = 6.894757  # 1e6 psi in GPa
opts = {'A': (20, 31), 'B': (35, 35), 'C': (20, 35), 'D': (25, 30)}
for label, e_gpa in (('E=200 GPa', 200.0), ('E=207 GPa', 207.0), ('E=210 GPa', 210.0)):
    e = e_gpa / GPA_PER_MPSI
    hits = [k for k, (lo, hi) in opts.items() if lo <= e <= hi]
    print(f'MD|Machine Elements Past Board|132 {label} = {e:.2f} Mpsi; ranges containing it: {",".join(hits)}')
