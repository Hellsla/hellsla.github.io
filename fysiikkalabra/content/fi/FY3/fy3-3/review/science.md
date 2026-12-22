VERDICT: PASS
CONTENT-HASH: 9fd86b49e3de01bf

## Blocking

## Polish
- lessons/FY3/fy3-3/sim.js:97 (`pRel: settling ? null : pRel`) — "Kirjaa mittaus" pressed within 1,5 s of a change writes the word `null` under "p mitattu", counts towards `min` 2 (so the predictions are revealed) and cannot be repeated at that T ("Sama T kuin edellisessä mittauksessa"). Reproduced in exp-1. The intro tells the student to wait and "p teoria" is right, so no wrong physics results — refuse a null reading in `templates/inquiry.js` (shared) or leave `pRel` out of simState while settling (then `exp_no_value` answers).
- content/fi/FY3/fy3-3/inquiry.json:14 — "Ainoa, mikä on muuttunut, on ilman lämpötila": the pressure has changed too, as the next question and Ydinajatus say — e.g. "Ilmaa ei ole lisätty, mutta sen lämpötila on noussut."
- lessons/FY3/fy3-3/lesson-answers.py:1 — the docstring promises the numbers of inquiry.json, but only the retrieval item is computed — add virhe (128), siirto (122; 404; 83,8) and check-2 (−273).

## Checked
- One script recomputed all lesson and inquiry numbers: gas table (100; 107,3; 114,6; 122,0; 129,3; 136,6), k = 0,37, θ₀ = −270 °C (least squares −271), −23,15 °C, 1,035, pred-1 2,00 and 1,41, virhe 128,2, siirto 121,7, mistakes 404 and 83,8, check-2 −273.
- Each choice item has exactly one correct option; the distractors are wrong and their feedback gives the right reason.
- Sim, new speed distribution: mean square speed is exactly 1 in the model's units, so ⟨E_k⟩ ∝ T and p ∝ T/V; mean speed ratio 0,707 / 1,000 / 1,414 at 150 / 300 / 600 K.
- Sim pressure in the browser: 46–58 (theory 50), 91–105 (100), 197–206 (200); V = 2,0 dm³ 43–54 (50); V = 0,5 dm³ 190–209 (200). Independent simulation: no offset, scatter about 4–8 units.
- Histogram: no bar is cut off at 100–600 K; the mean mark is at √(T/300 K).
- exp-1 locks V and exp-2 locks T; the simState keys give the stated values.
- Sim limits stated: two-dimensional, no mutual collisions, speed set by T; the conclusion separates assumption from result.
- p ∝ T states constant V and n and a thin gas; absolute zero is minimum energy, not no motion; temperature is kept apart from internal energy.
- Extrapolation and kelvin-scale figures are to scale; micro-model has equal boxes and particle counts.
- Scope is FY3; theory, summary, check items and exit ticket agree. Hash same at start and end.
