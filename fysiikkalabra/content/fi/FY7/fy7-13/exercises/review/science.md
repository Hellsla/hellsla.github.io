VERDICT: PASS
CONTENT-HASH: c820548ffccafc45

## Blocking
None.

## Polish
- exercises.json:221, 390, 460 (L2-03, L2-10, L3-03) — carried over: the solutions use tan θ = x : L, but the tasks do not say that the screen is perpendicular to the beam — add "kohtisuorassa sädettä vastaan".
- solutions.md:122 (L3-01) — carried over: "tulos pätee jokaiselle hilalle" holds where the second-order red exists (d > 1400 nm) — add that condition.
- solutions.md:258 (L3-05 c) — carried over: the substitution shown, (0,7374 − 0,74) : 0,74, gives −0,35 %, not −0,36 % — show 0,73737 or round to −0,4 %.
- solutions.md:254 and 256 (L3-05) — carried over: θ₂ is the second measurement's angle in a) and the second order's in b) — name the latter θ_{k=2}.

## Checked
- L2-11, new model answer: the phase difference grows from slit to slit, so for each wave another slit gives one nearly in antiphase. Checked with 300 slits at the first zero: slits j and j + 150 differ by half a period and the sum is zero.
- L2-11: "lähes kokonaan" still allows for the weak secondary maxima; the cause agrees with the correct option and its feedback.
- answers.py run: every numeric answer in exercises.json is within its tolerance, and every multiple-choice task has one correct option equal to `answer`. The unchanged tasks were not re-derived in this delta.
