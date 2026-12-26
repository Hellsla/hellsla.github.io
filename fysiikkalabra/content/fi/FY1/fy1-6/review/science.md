VERDICT: PASS
CONTENT-HASH: 4a98a1966626f3d0

## Blocking
(none)

## Polish
- inquiry.json, "johtopaatos" model answer — carried over from the previous report: its last lines name only the numbers of experiments 1 and 2 as model values, while the prompt asks about all the numbers; say "experiments 1–3" there.

## Checked
- git diff from the version last passed (commit 9f879606ef): of the lesson files, tests, pictures and simulation, only one line of assets/sims/fy1/fy1-6/sim.js changed, the text fill inside lab().
- That line draws a canvas text whose colour is ball A's orange in a darker orange (179, 84, 0). Only the letter "A" above ball A is drawn with that colour; every other caption keeps its colour.
- Read in sim.js: the model (v = g t; quadratic drag with its tanh and ln cosh solution), the constants, simState, the adapter, the scales, and the colours of ball A, its trail, curve and legend are untouched. The caption is still orange, so it still identifies ball A and cannot be taken for the blue velocity arrows.
- Not recomputed this time: the answers, experiments, figures and texts are unchanged, so the findings of the previous PASS report carry over.
- Hash the same at the start and the end.
