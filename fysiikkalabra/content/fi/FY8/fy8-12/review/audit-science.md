VERDICT: PASS
CONTENT-HASH: 22fe0a249b83aca9

## Blocking

## Polish
- inquiry.json:329 (siirto) — 60 keV is called the photons' *largest* energy, but one half-value thickness holds for a single photon energy; a real X-ray spectrum has a changing one — add "Oletetaan, että kaikkien fotonien energia on 60 keV ja säde on kapea". (Minor, B)

## Checked
- Read every line of the packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails.
- Rebuilt the seeded counts: paper 5/5/550/577 (none, alpha, beta, gamma), aluminium 5 mm 3/9/4/535, lead 590/332/175/89/57: all as quoted.
- Recomputed Am-241 1,6e5 ion pairs, 3,9e3 per mm, 60 keV box 4761 molecules, example 23,77 mm, siirto 5,57 %, its three mistake values.
- Half-value thicknesses from the XCOM coefficients in lesson-answers.py: Pb 5,5, Fe 12, Al 34, concrete 39, water 81 mm; the database was not opened.
- Energy axis and attenuation figure coordinates spot-checked: 12,6 eV, 60 keV, 662 keV; halves at 5,5, 11, 16,5 mm.
- Range (alpha, beta) kept apart from attenuation (gamma); narrow-beam limit, tube window and background stated.
- Photon interactions: energy regions in water and lead agree with the known crossovers.
- Biological chain ionisation, radicals, DNA; risk not ranked by radiation type alone.
- Figure tuntematon read in figures.py only. Not done: no screenshots existed, no figure or simulation was looked at rendered.
- Not judged: exercises, answers.py.

## Scores
- Dimension 1 (scientific accuracy): 5 — mechanisms, limits and numbers are right.
- Dimension 6 (physics of the assessment): 4 — sound; siirto lacks its single-energy assumption.
