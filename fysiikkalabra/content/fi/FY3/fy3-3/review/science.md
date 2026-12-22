VERDICT: PASS
CONTENT-HASH: fda5f071b98d91d9

## Blocking

## Polish
- content/fi/FY3/fy3-3/inquiry.json:14 — "Ainoa, mikä on muuttunut, on ilman lämpötila": the pressure has changed too — e.g. "Ilmaa ei ole lisätty, mutta sen lämpötila on noussut."
- content/fi/FY3/fy3-3/inquiry.json:297 (`siirto`) — p ∝ T is used without the "harva kaasu" condition that the theory gives; true for air at 101 kPa, so no wrong result — add "ilma on harvaa kaasua".
- content/fi/FY3/fy3-3/inquiry.json:391 — "kolme merkitsevää numeroa kuten taulukon lämpötiloissa": 27 °C has two; the result is a difference, so its precision comes from the whole degrees — "asteen tarkkuudella kuten taulukon lämpötilat".
- lang/fi.json:420 `exp_no_value` (shared) — recording while the pressure settles now answers "Simulaatio ei anna mitattavaa arvoa", which does not say that waiting helps — e.g. add "vielä; odota hetki".
- lessons/FY3/fy3-3/lesson-answers.py:1 — the docstring promises the numbers of inquiry.json, but only the retrieval item is computed — add virhe (128), siirto (122; 404; 83,8) and check-2 (−273).

## Checked
- One script recomputed the numbers: gas table (100; 107,3; 114,6; 122,0; 129,3; 136,6), k = 0,37, θ₀ = −270 °C (least squares −271), −23,15 °C, 1,035, pred-1 2,00 and 1,41, virhe 128,2, siirto 121,7, mistakes 404 and 83,8, check-2 −273.
- Every choice item has exactly one correct option; distractors are wrong and their feedback gives the right reason.
- Previous finding fixed: in the browser, recording within 1,5 s of a change adds no row in exp-1 or exp-2; after settling it records a number.
- Sim in the browser, theory in brackets: 25–40 (33), 44–54 (50), 91–104 (100), 188–209 (200); V = 2,0 dm³ 45–56 (50); V = 0,5 dm³ 186–219 (200).
- Independent port with random seeds: mean within about 1 % of theory, standard deviation 3–11 units.
- Speed distribution: mean square speed exactly 1 in model units, so ⟨E_k⟩ ∝ T; mean speed 0,707 / 1,000 / 1,414 at 150 / 300 / 600 K; the histogram agrees.
- exp-1 locks V and exp-2 locks T; simState gives the measured keys at the stated values.
- Model limits are stated (two-dimensional, no mutual collisions, speed set by T); the conclusion separates assumption from result.
- Extrapolation and kelvin-scale figures are to scale; micro-model has equal boxes and particle counts.
- Scope FY3; theory, summary, checks and exit ticket agree; absolute zero is minimum energy, not no motion.
