VERDICT: FAIL
CONTENT-HASH: 2f8384011b310e3d

## Blocking
- inquiry.json check-1 (correct option's feedback, and the "collide with each other" feedback) — **B, Major.** "Each hit pushes the wall as much as before, so the pressure grows with the collision rate." Pressure goes with the number of hits per unit wall area per second, not with the total number of hits. The simulation shows the total: halving V with its piston raises *osumia/s* by only about 1.47 (side walls ×2, top and bottom ×1 per particle, Lx 310 px, Ly 280 px), while p/p_ref doubles, so a student who checks this in the sim finds a contradiction. Fix: write "…so the number of hits on each square metre of wall per second doubles, and so does the pressure" (the same condition in the other option's feedback).

## Polish
- inquiry.json punnitus solution, Reasonableness — "5.00 · 0.041 ≈ 0.21 mol" uses a molar concentration that the student has not met yet and that comes from the result being tested. Better: check against the other rows of the table, or only backwards (the backwards check is already there).
- inquiry.json taulukko, correct feedback — "this constant becomes the molar gas constant R" is loose: the relative ratio 1 is proportional to R, it does not equal it. Better: "corresponds to".
- lesson.md "When you solve the equation of state for pressure…" and the Summary bullet 3 — "the pressure doubles when N or T doubles" leaves "the other quantities unchanged" implicit (C; one clause would make it explicit).

## Checked
- One script recomputed every number independently: worked example n = 0.2073 mol, m = 0.829 g, air 6.01 g; weighing m/M (0.2075/0.2064/0.2076/0.2068), mean 0.2071 → R 8.32; laske-r 8.302 and its three mistakes (121.7, 8302, 0.008302); kertaus 150 kPa; virhe 1.2 → 0.0829 mol; siirto 91 200 mol, 2645 kg, mistakes 9870 and 2.64, cold air 3367 kg; check-c2 1.068; check-2 3.0 and 1.69; exit ticket 0.601 mol; speed ratio √(29/4) = 2.69. All agree with the lesson.
- The invented weighing masses are within ±0.02 g of pV/(RT)·M, and they are labelled as example values. The vacuum-flask weighing removes the buoyancy correction.
- Taulukko: every pV/(NT) entry is consistent with its row.
- sim.js: impulse per perimeter gives exactly NkT/A, P_REF comes from pA = NkT, T and N rescaling hold <vx²> = <vy²> = kT/m, and the model and calc boxes state the limits (2D, no collisions between particles, speeds unchanged when V changes).
- exp-1 and exp-2: the locks isolate N, the keys hitRate and pMeasured exist in simState, and N = 50 can be reached with the slider step of 10.
- Every choice item has exactly one correct option, and every distractor's feedback is physically right. pred-1's "more often but weaker hits" (mv ∝ √m) is correct.
- Model limits (high p, low T, condensation) and the kelvin requirement are stated where the law is used. Units 1 Pa·m³ = 1 kPa·l = 1 J are correct.
- Figures: the mole bars are about 4 : 29 : 44, the arrow ratio is 2.7, the factor diagram is right, and the formula section names the ideal gas law.
- Significant-figure reasoning in the solutions names the datum that really limits the result.

## Scores
- 1 Physics and mathematical correctness: **3**. Everything recomputes and the models and conditions are sound. One unstated condition (B, Major) in check-1's mechanism, which conflicts with the sim's own readout.
- 6 Experimental reasoning (physics of models and uncertainty): **4**. Controlled variables are isolated, the scatter of the sim and of the weighing is stated, and model and example data are kept apart. The uncertainty is only described in words.
