# Why the app tests fail (Job 4, diagnosis only, no code changed)

Run on 2026-11-25 against a copy of the app code (`QBank App/web`) plus the published data in `app/www/data`, in a scratch folder with `jsdom` installed. `test-logic.js` shows 1 failure and `test-ui.js` shows 3, the same four John listed. (The "editor" one is "editor shows Filed under pickers with the current subject area".) The data and code are the PC's own sync output, so the failures reproduce here.

## One data fact behind two of them

25 cards carry two subtopics in the Subtopic field ("A; B"). All are in Power Plant Design with Renewable Energy: 18 Gas turbine plants (for example "Set up and operation; Metrics and performance"), 7 Hydroelectric power plants. `DECISIONS.md` says "A; B" in Subtopic means two subtopics, so this is intended. The app lists such a card under each subtopic (`store.js` line 94).

## 1. test-logic.js: "no question appears twice in outline tree"

Cause: the check counts every appearance in the tree, and those 25 cards appear twice (once per subtopic). The test is out of date, not the app. The next check, "outline tree covers all questions", passes.

Proposed fix (test only): count a card once per topic instead. For each topic node, collect its direct ids and its subtopics' ids into a Set, add one per topic to `seen`, and keep the "exactly once" rule at topic level. A card in two topics of the tree would still be caught.

## 2. test-ui.js: "axis header shows the live total"

Cause: a real, small app bug. The Topics axis header shows 24564 instead of 24539 (the Sources header shows 24539 correctly). `countSelection` in `store.js` (line 322) adds up the counts of a node's children, so a two-subtopic card is counted twice in its topic, its area and the axis total. The comment above `countSelNodes` says the rule is "number of DIFFERENT cards under it, not a sum of its children", and `countSelNodes` follows it, but `countSelection` (used for the live counts) does not. The row counts match only while no filter is on a double-filed card.

Proposed fix (app code, 4 lines): in `countSelection`, build for each node the Set of eligible ids from its own `qids` plus its children's sets, and store `set.size` in the map; return sets up the walk. Then the test passes unchanged.

## 3. test-ui.js: "all 548 drill answers are well-formed"

Cause: the test is out of date. 224 of the 548 answers have a text `value` such as "Pk" or "T2", not a number. These are the "fresh numbers" and lesson problems; `drill.js` (line 332) evaluates the text against the problem's random numbers when it builds the question. The test only accepts finite numbers, so it fails on all 224. All 548 have a label. I checked this using `data/drills.json` only.

Proposed fix (test only): accept `typeof value === 'number' && isFinite(value)` or a non-empty string; still require the label. A stronger check would run each string through the same `calc` as `drill.js`, which needs the app loaded.

## 4. test-ui.js: "editor shows Filed under pickers with the current subject area"

Cause: the test is out of date. In the card editor the Subtopics row is now a button that opens a multi-pick list (`cards.js` line 322, class `fu-multi`), not a `<select>`. The test looks for `.fu .fu-row select` and expects 3; there are 2 (subject area and topic). The first picker does show "Machine Design 1", the right value.

Proposed fix (test only): expect 2 selects and one `.fu .fu-multi` row; the lines after it use only `fuSel[0]` and `fuSel[1]`, which stay valid.

## Summary

Three of the four are stale tests; one (number 2) is a real counting bug with a four-line fix. I changed no code in the repository.
