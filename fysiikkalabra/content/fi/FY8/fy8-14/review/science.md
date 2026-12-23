VERDICT: PASS
CONTENT-HASH: 922c761c2ad28615

## Blocking
(none)

## Polish
- lesson.md:15 (figure rontgen, aria-label) — "Luihin osuvat fotonit pysähtyvät": the text says part of them passes (half-value thickness 1,1 cm) — "Suuri osa luihin osuvista fotoneista pysähtyy".
- inquiry.json:134 (simulaatio.calc) — the line share is counted for any tumour, not one — "jonkin kasvaimen keskipisteestä".

## Checked
- Changes since the last PASS: pictures of `rontgen` and `sadehoito`, their leader lines and body outline in figures.py, and `pending` in sim.js. No text or number changed.
- `rontgen` viewed: electrons from cathode to anode; the light shadows on the detector lie where straight rays from the anode through the two bones meet it.
- `sadehoito` viewed: five beams cross only at the tumour, 5 · 0,40 Gy = 2,0 Gy. `pet`, `kontrasti` (halving at 1,1, 2,2 and 3,4 cm) and `mittari` also right.
- Simulation run in the browser: N = 10/20/50/200/1000 gives 4,1/1,0/1,0/0/0 cm and 30/20/30/32/28 %, the same as lesson-answers.py and the texts. `pending: ['virhe']` appears only when there is no distance (N = 0, no tumour, single photons).
- Recomputed: example 2,353, 4,198, ratio 3,59; annihilation 8,187·10⁻¹⁴ J = 511 keV; siirto 772 MBq (116,6, 304,8); check 2 1,24·10²⁰ Hz (1,24·10¹⁷, 7,71·10³⁸).
- Tc-99m 6,3 % after a day; Am-241 98,4 % after 10 a; 25 kGy ↔ 6 K; lead 3,9 : 0,26 = 15.
- Table: ratios 6,7 and 2,2; 20 cm of tissue passes 0,05/1,7/3,4 % from the rounded thicknesses, 0,05/1,6/3,3 % from the unrounded ones as stated.
- One right option in each choice; coincidence, time of flight and dose limits right.
- Hash the same at the start and the end.
- Not checked from sources: patient doses, attenuation coefficients.
