VERDICT: PASS
CONTENT-HASH: 35ea0bc3b26134d7

## Blocking
- None.

## Polish
- None.

## Checked
- The sim.js diff since round 1 (320bbe4 → a246d42) is one line. `p.stroke(...INKC)` is restored before the finger-line loop (sim.js:121), so the Polish item from round 1 is fixed. The capture fy5-8-sim-1280.png shows the three finger lines on the hand.
- The stroke state after the loop does not leak into later drawing: the x dimension arrow sets its own stroke, and the force arrows use force(). The model is unchanged: F = −kx, F_k = F_v = kx, E_p = ½kx², k = 20/50/80 N/m, and the simState keys F, Fk, Fv and Ep are the ones the experiments use.
- No fi text changed since round 1 (git diff of content/fi/FY5/fy5-8 outside review/ is empty).
- I recomputed the answers in one script, and they match the round-1 values: the predictions (2,5 and 5,0 N; 0,0625, 0,250 and 1,00 J), the slope 40 N/m, the worked example (392,4 N/m; 0,1766 J), mittaus (300 g → 30 N/m), siirto (0,45 J; 3,35 m/s; 12 km/h), check-2 (50 N/m; +10 N), check-3 (0,15 m; N ≈ 59 N) and the exit ticket (1,0 J).
- The full-review findings of round 1 still hold: the definitions, the stated conditions (proportional limit, slow stretching, equilibrium position), the Newton's third law pairs, the assessment options and feedback, the experiment isolation and the scope (FY5, no period or ω). Hash identical at start and end.
