VERDICT: FAIL
CONTENT-HASH: 2f8384011b310e3d

## Blocking
- inquiry.json check-1 (correct option's feedback, and the "collide with each other" feedback) — **B, Major.** "Each hit pushes the wall as much as before, so the pressure grows with the collision rate." Pressure goes with the number of hits per unit wall area per second, not with the total number of hits. The simulation shows the total: halving V with its piston raises *osumia/s* by only about 1.47 (side walls ×2, top and bottom ×1 per particle, Lx 310 px, Ly 280 px), while p/p_ref doubles, so a student who checks this in the sim finds a contradiction. Fix: write "…so the number of hits on each square metre of wall per second doubles, and so does the pressure".

## Polish (all Minor)
- inquiry.json punnitus solution, Reasonableness — "5.00 · 0.041 ≈ 0.21 mol" uses a molar concentration that the student has not met yet and that comes from the result being tested. Keep only the backwards check.
- inquiry.json taulukko, correct feedback — "this constant becomes the molar gas constant R": the relative ratio is proportional to R, not equal to it.
- lesson.md "When you solve the equation of state for pressure…" and the Summary bullet 3 — add "the other quantities unchanged" to "the pressure doubles when …".

## Checked
- One script recomputed every number independently, and all agree: worked example (0.2073 mol, 0.829 g), weighing m/M, the mean and R, laske-r and its mistakes, kertaus, virhe, siirto (2645 kg) and its mistakes, check-c2, check-2, the exit ticket, and the speed ratio 2.69.
- The example masses are within ±0.02 g of pV/(RT)·M and are labelled. Every taulukko row is consistent.
- sim.js: impulse per perimeter gives NkT/A, and P_REF comes from pA = NkT. Its limits are stated in the boxes.
- exp-1 and exp-2 isolate N, and their keys exist in simState. Every choice item has exactly one correct option, and every distractor's feedback is right.
- Model limits, the kelvin requirement and units are stated where the law is used. Figures match their numbers.

## Scores
- 1 Physics and mathematical correctness: **3**. Everything recomputes and the models and conditions are sound. One unstated condition (B, Major) in check-1's mechanism, which conflicts with the sim's own readout.
- 6 Experimental reasoning (physics of models and uncertainty): **4**. Controlled variables are isolated, the scatter of the sim and of the weighing is stated, and model and example data are kept apart. The uncertainty is only described in words.
