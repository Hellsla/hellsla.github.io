VERDICT: PASS
CONTENT-HASH: ebc9306d432a7034

## Blocking
None.

## Polish
1. lessons/FY3/fy3-1/sim.js:112 — the 3 px arrow floor still acts at the smallest weights: all of 1 kg on the Moon, Mars and Earth draw the same 3 px arrow, and at 10 kg on the Moon (proportional 2.4 px) it looks like a flat dash. Experiment 2 at 10 kg otherwise reads correctly (14.4 px Earth, 36.4 px Jupiter) — say in `howto` that the very smallest arrows have a minimum length.
2. content/en/FY3/fy3-1/inquiry.json:107 — "a force meter measures it regardless of what is under the meter" holds when the meter is held at rest (the Cupola photo shows the free-fall case) — add "as long as the meter is held still".
3. content/en/FY3/fy3-1/inquiry.json:117 — "at the surface of the celestial body": the simulation draws ground on Jupiter, while the lesson says the value is for the cloud tops — repeat that here.
4. lessons/FY3/fy3-1/sim.js:112 — the weight arrow is at the right-hand edge of the weight, not on its centre line — centre it if the mass label allows.

## Checked
- Recomputed: worked example 1177.2 N and 445.2 N; 70 kg → 687 N; ratios 0.165 and 0.378; self-check 9.0 cm; exit ticket 7.5 cm, 129.6 N, 784.8 N.
- Inquiry: 4.5 cm; 98.1, 294.3 and 248 N; 3.5 N; 4.91 N; 72.67 N; 14.7 N; 8.8 m/s²; every mistake value (19.44, 117.72, 7.41, 0.114, 44.9) comes from the error its feedback names.
- Each choice item has exactly one correct option; distractors are wrong and their feedback is right.
- Both graphs are to scale: points and line ends recomputed from the coordinates.
- Force meter figure: extensions x and 2x, arrows G and 2G in the ratio 1 : 2. The backpack picture fits a 1 : 6 extension for a plausible unloaded length.
- Simulation run on the English preview at seven settings (1–30 kg, all four bodies): g and G right; stretch and arrow in simState proportional to G; bars proportional to g; no page errors.
- New 750 N scale: the largest weight, 744 N, stays on the ruler and its 109 px arrow fits the canvas; pointer reads 294 N and 744 N correctly.
- Experiments: each locks the other parameter, and simState gives the measured keys; the masses the text names are within 1–30 kg.
- Scope: G = mg and force as a measure of interaction only; Newton's second law is deferred to FY4.
