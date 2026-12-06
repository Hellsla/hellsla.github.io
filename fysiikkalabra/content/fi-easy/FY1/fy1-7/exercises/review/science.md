VERDICT: PASS
CONTENT-HASH: 7322b93fbd77c482

## Blocking

## Polish
- content/fi-easy/FY1/fy1-7/exercises/exercises.json:143 — with $\rho = 1{,}29\,\text{kg/m}^3$ now given in the task, the $10^{1}$ distractor's error is really "ignoring the given density" (the guessed $0{,}1\,\text{kg/m}^3$); the physics and numbers stay right — optionally say "annettu tiheys jätetään huomiotta, ilma tuntuu painottomalta" and refer to "tehtävässä annettu" instead of "MAFY-taulukon mukaan".
- exercises.json:132 — the given $1{,}29\,\text{kg/m}^3$ is the $0\,{}^\circ\text{C}$ value (a room is about $1{,}20\,\text{kg/m}^3$); a C-level simplification that cannot change the order of magnitude, and the solution states the condition; optionally write "noin $1{,}2\,\text{kg/m}^3$" or add "($0\,{}^\circ\text{C}$)".
- exercises.json:132 — the data sentence now comes after the question; put the density before "Arvioi ensin päässä …" so the question is last.

## Checked
- Round-2 finding fixed: the task now gives the air density, so no outside value is needed.
- Recomputed: $m = \rho A h = 1{,}29\cdot60\cdot3 = 232\,\text{kg}$, mantissa 2,3 → $10^{2}$; R1 holds.
- R2: $h = 2{,}5\ldots3{,}5\,\text{m}$, $\rho = 1{,}2\ldots1{,}29\,\text{kg/m}^3$ → $180\ldots271\,\text{kg}$, all $10^{2}$; ranges defensible.
- Distractors recomputed: $10^{1}$ → $18\,\text{kg}$; $10^{3}$ ($h = 30\,\text{m}$) → $2{,}3\cdot10^{3}\,\text{kg}$; $10^{5}$ (room of water) → $1{,}8\cdot10^{5}\,\text{kg}$: all right, each names an error.
- Exactly one correct option, matching `answer`; solution uses the same $1{,}29\,\text{kg/m}^3$ as the task, symbolic first, rounding rule and range check.
- answers.py runs; its assertion matches my values. Options fit 360 px.
- Hash the same at start and end.
