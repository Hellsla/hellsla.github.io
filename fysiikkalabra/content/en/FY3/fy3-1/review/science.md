VERDICT: PASS
CONTENT-HASH: 3cfc3db5088394e2

## Blocking
None.

## Polish
1. lessons/FY3/fy3-1/sim.js:112 — the 3 px arrow floor acts in Experiment 2 itself: at 10 kg the arrow is 3 px on the Moon (proportional: 0.7 px) and 4.4 px on Earth, so it does not show the 1 : 6 ratio, although `howto` tells the student to follow it. Pointer, bars and numbers are right — say in `howto` that the smallest arrows have a minimum length.
2. lessons/FY3/fy3-1/sim.js:112 — the weight arrow is drawn at the right-hand edge of the weight, not on the line through its centre — move it to the centre line if the mass label allows.
3. content/en/FY3/fy3-1/inquiry.json:107 — "a force meter measures it regardless of what is under the meter" assumes that the meter is held at rest (the Cupola photo in the lesson shows the free-fall case) — add "as long as the meter is held still".
4. content/en/FY3/fy3-1/inquiry.json, `simulaatio` `model` — "at the surface of the celestial body": the simulation draws ground on Jupiter, while the lesson says the value is for the cloud tops — repeat that here.

## Checked
- Recomputed: worked example 1177.2 N and 445.2 N; 70 kg → 687 N; ratios 0.165 and 0.378; self-checks 9.0 cm; exit ticket 7.5 cm, 129.6 N and 784.8 N.
- Inquiry: 4.5 cm; 98.1, 294.3 and 248 N; 3.5 N; 4.91 N; 72.67 N; 14.7 N; 8.8 m/s²; every mistake value (19.44, 117.72, 7.41, 0.114, 44.9) comes from the error its feedback names.
- Each choice item has exactly one correct option; the distractors are wrong and their feedback is right.
- Both graphs are to scale: points and line ends recomputed from the coordinates.
- Force meter figure: extensions x and 2x, arrows G and 2G in the ratio 1 : 2. The backpack picture is compatible with the 1 : 6 extension for a plausible unloaded length.
- Simulation run on the English preview at six settings: g, G, stretch and arrow in simState are proportional to G; pointer and bars agree; the longest arrow (100 kg, Jupiter) fits the canvas; no page errors.
- Experiments: each locks the other parameter, and simState gives the measured keys.
- Scope: G = mg and force as a measure of interaction only; the link to Newton's second law is deferred to FY4.
