VERDICT: PASS
CONTENT-HASH: c9b8b613e21a624c

## Blocking
(none)

## Polish
- lesson.md:65 — "niiden massa muuttuu kahdeksi fotoniksi": the pair turns into photons and its rest energy becomes their energy — "niiden massaa vastaava energia siirtyy kahdelle fotonille" (carried).
- lesson.md:19 (figure rontgen, aria-label) — "Luihin osuvat fotonit pysähtyvät": part of them passes — "Suuri osa luihin osuvista fotoneista pysähtyy" (carried).
- inquiry.json:134 (simulaatio.calc) — the line share is counted for any tumour — "jonkin kasvaimen keskipisteestä" (carried).

## Checked
- Every line that differs from the fi version read; formulas, numbers and right options are the same as in fi.
- Changes since the last PASS: pictures of `rontgen` and `sadehoito`, and `pending` in sim.js (shared with fi).
- `rontgen` viewed: electrons from cathode to anode, light shadows where rays through the bones meet the detector. `sadehoito` viewed: five beams cross only at the tumour, 5 · 0,40 Gy = 2,0 Gy.
- Simulation run in the browser (fi page, same code): N = 10/20/50/200 gives 4,1/1,0/1,0/0 cm and 30/20/30/32 %, as the feedback and the model answer say; `pending` only when there is no distance to show.
- Recomputed: example 3,59; annihilation 511 keV; siirto 772 MBq and its mistakes; check 2 1,24·10²⁰ Hz and its mistakes; Tc-99m 6 % after a day; lead ratio 15.
- Added explanations (spectrum, half-value thickness, intensity, metastasis, noise) are right.
- Hash the same at the start and the end.
- Not checked from sources: patient doses, attenuation coefficients.
