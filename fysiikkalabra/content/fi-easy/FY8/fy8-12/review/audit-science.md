VERDICT: PASS
CONTENT-HASH: 13cb975a164ec2c9

## Blocking

## Polish
- inquiry.json:329 (siirto) — 60 keV is called the photons' *largest* energy, but one half-value thickness holds for a single photon energy; a real X-ray spectrum has a changing one — add "Oletetaan, että kaikkien fotonien energia on 60 keV". (Minor, B)

## Checked
- Read every line of the fi-easy packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails.
- Rebuilt the seeded counts: paper 5/5/550/577 (none, alpha, beta, gamma), aluminium 5 mm 3/9/4/535, lead 590/332/175/89/57: all as quoted here.
- Recomputed Am-241 1,6e5 ion pairs, 60 keV box 4761 molecules, 4 MeV box 1,2e5 pairs, example 23,77 mm, siirto 5,57 % and its three mistake values.
- Half-value thicknesses from the XCOM coefficients in lesson-answers.py: Pb 5,5, Fe 12, Al 34, concrete 39, water 81 mm; the database was not opened.
- Attenuation figure coordinates spot-checked: halves at 5,5, 11, 16,5 mm; aluminium 0,60 at 25 mm.
- The added explanations (ionipari, kantama, radikaali, intensiteetti, vaimennuskerroin) are right; range is kept apart from attenuation; narrow-beam limit, tube window and background are stated.
- Photon interactions: energy regions in water and lead agree with the known crossovers.
- Identification by absorbers and the risk of internal emitters keep their conditions.
- Not done: no screenshots existed; no figure or simulation was looked at rendered; the task figure tuntematon was not opened again for this version.
- Not judged: exercises, answers.py.

## Scores
- Dimension 1 (scientific accuracy): 5 — mechanisms, limits and numbers are right.
- Dimension 6 (physics of the assessment): 4 — sound; siirto lacks its single-energy assumption.
