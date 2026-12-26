VERDICT: PASS
CONTENT-HASH: 73c909c685321706

## Blocking

## Polish
- lesson.md:121 — "Kitkan ja ilmanvastuksen tekemä negatiivinen työ kasvaa jokaisella kuljetulla metrillä": a negative quantity that "grows" is ambiguous; the Kaava section already says it exactly ("sen itseisarvo kasvaa") — "Kitkan ja ilmanvastuksen tekemän negatiivisen työn itseisarvo kasvaa …".
- lesson-answers.py:889–897 — RK4 steps straight across the bends of the straight track (v 14.0099 m/s), while sim.js splits the step exactly (14.0071 m/s); no published number changes — use the same splitting.

## Checked
- Both blocking items of the previous report are fixed: pred-3's feedback says "keskimäärin", and the conclusion's prompt now asks where the mechanical energy goes, as its 4th criterion requires. The start from rest is stated in the theory.
- Worked example (924.16 − 1569.6 = −645.44 J; 9.90 m/s; 41 %; 27 N), cart (36 J, 6.0 m/s), virhe (43.6 J, 4.2 and 6.4 m/s), siirto 4.852 m/s and check-2 14.69 m/s with every mistake value: recomputed with own formulas, all agree.
- Experiment values from an independent energy balance: v 14.007 m/s; 100 N: −4.737 kJ; 200 N: s 45.94 m, h2 7.659 m, −9.188 kJ: agree with the feedback and the model answer.
- Simulation run in the browser with eight settings (both tracks, F 0–300 N, h1 5–20 m, 400 and 800 kg): v_pohja, h2 and s agree with theory to four decimals, ΔE_mek = W within 0.04 J.
- sim.js: Newton's second law along the track, energies from the state, W from −F s; bars to one scale; the model's limits are stated. The simulation tests' changes add assertions and loosen none.
- Experiments 1–3 lock everything but the varied parameter, and the measured keys exist in simState.
- Derivation of the work–energy relation, signs of work, displacement against distance, and the two meanings of W: correct, conditions stated.
- Figures: laakso (car 2 at h/2, speeds 1 : √2, equal bar sums), tyo (directions, W signs), palkit (160 − 64 = 96), hero: correct.
- Every choice has exactly one correct option with right feedback; exit ticket, check-3 criteria, summary and theory agree.
- Scope within FY4; hash the same at start and end.
