VERDICT: PASS
CONTENT-HASH: 32f0dc9713654471

## Blocking

## Polish
- lessons/FY6/fy6-13/lesson-answers.py:1031-1034 — the old retrieval numbers (`kertaus`, `kertaus-nomm`, `kertaus-mult`: 300 V over 2,0 mm) belong to no task now; the retrieval item asks about 4,0 kW for 1,0 ms (keys `kertaus-E…` at the end) — delete the stale keys.
- inquiry.json ennuste-1, ennuste-2 feedback — the charge is given as "89 nC" there and as "88,5 nC" in the conclusion's model answer and the sim readout (both round 88,54 nC); use one.

## Checked
- sim.js diff HEAD~1..HEAD: drawing only. `model()`, `cap()`, `MAT`, the sliders, `onSource`, the adapter, the readout strings and `window.simState` (A, d, U0, eriste, lahde, er, Emax, C, Q, U, E, W, lapilyonti, purkautui, labels) are byte-identical. Molecules' negative half faces the + plate; field lines + to −.
- One script recomputed every number from the task data: C = 88,54 pF; koe-1 Q 44,3/88,5 nC and W 11,1/44,3 µJ (×4); koe-2 C halves when d doubles; koe-3 glass U = 0,179 kV and W = 7,91 µJ with Q fixed; koe-5 breakdown above 3,0 kV over 1,0 mm; paper 0,010 mm gives 160 V; example 6,75 J, 6,75 kW → 6,8 kW, Q = 0,045 C, 3,4 s; pysähdy 2,0 mJ; retrieval 4,0 J; Etsi virhe 0,034 J and all three distractor values; siirto 190,35 µJ (source 380,7 µJ, Q 42,3 µC); check 3 11,98 J; exit 1,2 mC. All agree with lesson-answers.py and the text.
- Experiments: each one locks everything but its varied parameter. In koe-3, `lahde` comes last in `initial`, so the charge stored is the air value at 1,0 kV. No setup reaches breakdown except koe-5, where breakdown is meant.
- Models and conditions: the plate formula comes with "small gap, no edge effects, dielectric fills the gap"; the half-energy loss is stated as a result of the constant-voltage-with-resistance model, not as a general law; charging and discharging are only qualitative (scope note respected); no capacitor connections.
- Causality: polarisation weakens the field, so U falls at fixed Q; the connected/disconnected table and the field's work on the slab are right.
- Predictions: exactly one correct option each; every distractor's feedback is right. tarkistus-1/2 are the same.
- Figures: the charge and discharge curves are symmetric, with negative discharge current; the energy figure's triangle is ½QU.
- Heat wording follows the guardrail; safety statements correct.
