VERDICT: PASS
CONTENT-HASH: be6fe318f7a516c3

## Blocking

## Polish
- inquiry.json:284 — a student who forgets to convert 0.300 TJ gets 360 − 9 − 0.3 = 350.7, which falls inside the 2 % band of the mistake value 351 (read from templates/inquiry.js, not run) and is told "You subtracted only the heat of the grid", which is not what they did; the advice to subtract 300 GJ is still right — word the feedback for both errors, e.g. "Either the consumers' energy is missing or 0.300 TJ was subtracted without converting it: 0.300 TJ = 300 GJ." (same in the other language versions if they share the value).
- lesson.md:15 — in the chain figure the third downward arrow leads from "Surroundings, heat" to "heat to the surroundings", so heat already in the surroundings seems to go there again — drop that arrow when the picture is next redrawn.

## Checked
- All numbers of the worked example, quick checks, inquiry tasks, mistakes, hints and exit ticket recomputed in one script: 340 kJ, 380 kJ, 160, 3.2, 66 MJ, 51 GJ, 7.3, 100, 2800; all agree.
- Prediction 2: 1361 W/m² · πR² · 3600 s = 6.2 · 10^20 J against 620 EJ in 2023; the thousand-year option gives 41 days ("about 40").
- 16 of the 28 simulation values recomputed independently (photon, U-235, M 9, OL3, Finnish electricity and others); all agree after rounding. Estimates are marked as such.
- Simulation code: E = m · 10^k, logarithmic position, prefixes and rung names right; E_MJ and E_EJ give the measured values in both experiments.
- Experiments 1 and 2 set an item that exists in the menu, and the captures show 10 MJ and 620 EJ.
- Scale figures: the energy axis puts every dot at its log value; branch widths 200 : 600 : 800 match in the capture.
- Exactly one correct option in every choice item; every distractor's feedback is right.
- Scope: energy forms without expressions, no force, work, power or efficiency formula; lightning, food and efficiency magnitudes realistic.
- Significant figures and rounding reasons name the limiting datum.
