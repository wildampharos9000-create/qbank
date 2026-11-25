# Brief: second check of the generated drill problems (cloud, 2026-11-25)

The app's Drill tab makes problems with fresh numbers each time: each problem has `vars` (number ranges), `calc` (formulas the app works out, in the app's own syntax: `^` power, `sin/cos/tan` radians, `sind/cosd/tand` degrees, `pi`, `round(x,dp)`), a stem, an ask and a worked line. Nobody has checked their arithmetic independently. Your page `page-N/items.json` holds each problem with three draws already rendered by the app's own code (`render.js`): the stem, the ask, the worked line and the answer the app will grade against (`value`, `dp`, `tol`; default tolerance is 1% relative).

For every problem on your page:
1. Read the stem and ask as a board examinee would. Is it complete, one reading, physically sensible, units stated? (Same spirit as the verification skill's question check.)
2. Solve the three draws yourself in one `calc.py` in your page folder, from first principles and standard constants (g = 9.80665 or 32.174, 1 Btu = 778.17 ft-lbf, 1 hp = 550 ft-lbf/s = 0.7457 kW, etc.), WITHOUT copying the item's `calc` formula. Print one line per problem: your values, the app's values, OK or MISMATCH.
3. Compare with the app's answer. Within the tolerance is OK. A mismatch: find the cause (wrong formula, wrong constant, unit slip, a rounded intermediate, a convention). Also check the worked line shows the same numbers and method.
4. Note any range that can give a nonsense case (negative, impossible geometry, a value outside normal practice) and any problem with very few different number sets (`distinct300` under 10).

Write `findings.md` in your page folder: one line per problem `key: OK` or `key: PROBLEM - what is wrong - the fix (new formula, constant, range or wording, exactly as it should go in the drillbank JSON)`. Use the textbook or standard as the authority, and cite it (web lookup) when a constant or convention is in question. Do not edit the drillbank files or anything outside your page folder. Never read token or key files.

Reply in at most 10 lines: problems checked, OK count, problem count, each problem key with one phrase. No problem text.
