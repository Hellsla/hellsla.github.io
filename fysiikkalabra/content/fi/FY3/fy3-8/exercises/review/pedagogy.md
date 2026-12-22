VERDICT: PASS
CONTENT-HASH: f68701b76c72b34e
SCOPE: delta added-exercise from d5da62db5dfdd014 base 7c23a78e2fbb
## Blocking
(none)
## Polish
- solutions.md fy3-8-L2-11, "Arvio päässä" — the head estimate rounds α to 10^-5 and ΔT to 10, gives 10^-1 m and then says it is a tenfold error, so the "estimate first" step the task asks for leads to a wrong option — show a head estimate that works (12·1000·40 = 480 000 and ·10^-6 gives about 0,5 m) and note that rounding every factor to a power of ten can be off by a factor of ten.
- exercises.json fy3-8-L2-11 — the fourth rail task in the set (L1-09, L2-03, L3-04) — acceptable, but change the context (a bridge, a pipeline) if a further task is added.
## Checked
- Added fy3-8-L2-11 (1 km steel rail, order of magnitude of Δl = αl₀ΔT): level 2 fits (km to m conversion, three factors, estimation).
- Distractor numbers check (0,012 m, 0,048 m, 4,8 m, 3,8 m for 313 K); each feedback names the error; the ΔT in K versus °C misconception is repaired.
- The reason list separates the formula from "steel is stiff", from a missing l₀ (unit check) and from ΔT + 273.
- The solution covers the seven steps, the given values, the conversion and a check that explains expansion joints.
- Captures not opened.
