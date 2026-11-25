units-machine-design|d3: OK
units-machine-design|x1: PROBLEM - `w` (up to 0.5 in) can exceed half the shaft diameter `d` (e.g. `hp=10, N=1750, ss=8000` gives `d=0.612` in with `w=0.5` in, impossible keyway geometry) - add `"ensure": ["w <= d/3"]` (or `["w < 0.35*d"]`) in `units-machine-design.json`
units-pressure|e1: OK
units-pressure|e2: OK
units-pressure|e3: OK
units-pressure|e4: OK
units-pressure|e5: OK
units-pressure|e6: OK
units-pressure|a1: OK
units-pressure|a2: OK
units-pressure|a3: OK
units-pressure|a4: OK
units-pressure|a5: OK
units-pressure|d1: OK
units-pressure|d2: OK
units-pressure|d3: OK
units-pressure|x1: OK
units-temperature|e1: OK
units-temperature|e2: OK
units-temperature|e3: OK
units-temperature|e4: PROBLEM - `distinct300` is 5 (under 10) because `k` only picks from 5 values - expand `k` pick list or use `{"min": 2, "max": 8, "step": 0.5}` in `units-temperature.json`
units-temperature|e5: PROBLEM - `distinct300` is 5 (under 10) because `tk` only picks from 5 values - add more cryogenic boiling points to `tk.pick` or use `{"min": 4, "max": 120, "step": 2}` in `units-temperature.json`
units-temperature|a1: OK
units-temperature|a2: OK
units-temperature|a3: OK
units-temperature|a4: OK
units-temperature|d1: OK
units-temperature|d2: OK
units-temperature|x1: OK
units-thermal|e1: OK
units-thermal|e2: PROBLEM - `distinct300` is 7 (under 10) because `M` only picks from 7 values - add more gas molecular weights to `M.pick` or use `{"min": 4, "max": 64, "step": 2}` in `units-thermal.json`
units-thermal|e3: OK
units-thermal|e4: OK
units-thermal|e5: PROBLEM - `distinct300` is 5 (under 10) because `i` only picks from 5 values - replace lookup index `i` with continuous `cp` and `R` ranges (with `ensure` so `cp > R/778.17` and `k` is 1.1-1.67) in `units-thermal.json`
units-thermal|a1: OK
units-thermal|a2: OK
units-thermal|a3: OK
units-thermal|a4: OK
units-thermal|a5: OK
units-thermal|d1: OK
units-thermal|d2: OK
units-thermal|d3: OK
units-thermal|x1: OK
units-volume-flow|e1: OK
units-volume-flow|e2: OK
units-volume-flow|e3: OK
units-volume-flow|e4: OK
units-volume-flow|e5: OK
units-volume-flow|e6: OK
units-volume-flow|a1: OK
units-volume-flow|a2: OK
units-volume-flow|a3: OK
units-volume-flow|a4: OK
units-volume-flow|a5: OK
units-volume-flow|d1: OK
units-volume-flow|d2: OK
units-volume-flow|d3: OK
units-volume-flow|x1: OK
