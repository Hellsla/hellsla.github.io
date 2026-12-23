VERDICT: PASS
CONTENT-HASH: 8bde19f2c71afb4a

## Blocking

## Polish
- inquiry.json:197 — at the optional speed 0.15 m/s the sim records Δt = 0.67 s (rounded), so the table gives e·Δt = −20.1 mV·s, not exactly the "same at every speed" −20. — lisää esim. "(pyöristystä lukuun ottamatta)".
- inquiry.json:103 — "if you change the controls during the motion, the coil returns to the start" is true of the steady run; in the move-it-yourself mode the speed slider v leaves the coil where it is (it sets only the arrow keys' speed). — Limit the sentence to the steady run.
- lesson.md:168 — the alt text says the crosses are evenly spaced, but in the picture the columns are unevenly spaced and there is a gap around the rod. The label and the text carry the uniform field. — Drop "evenly spaced" from the alt text.

## Checked
- All numbers of the lesson, inquiry.json and exit ticket recomputed with my own script; they match lesson-answers.py (0.20 V, 0.80 mV, 8.0 V, 0.30 V, 1.6e-13 N, 0.72 V, 4.8 V, 0.50 V, 20 mWb).
- Sim run in the fi-easy preview at seven (v, B, N) settings: e_tulo, t_tulo and e_sisalla equal −NBlv, l/v and 0.
- Move-it-yourself: at x = 0.03, 0.09, 0.15, 0.061 (moving back) and 0.35 m, Φ = Bl·overlap and e = −N·dΦ/dt with the coil's real speed, the sign reversing with the direction; no result is recorded from a hand run.
- The new model sentences (voltage from your speed, at most 0.5 m/s) match the code; the coil's motion is smoothed, not the voltage. The field tint is now uniform.
- koe-1 isolates v and koe-2 N; both lock the rest and force the steady run.
- Graph figure to scale: breaks at 0.5, 1.5, 2.5, 3.5 s; 2.0 mWb; ∓20 mV.
- Rod figure: v right, B into the page, so the electron's F_m points down, F_s up, E down, top end positive. Flux figure: 5, 3 and 0 lines.
- Average and instantaneous voltage are kept apart, also in the exit ticket (tangent slope zero at the peak).
- Each choice item has exactly one correct option; every distractor's feedback is right.
- Splitting the sentences kept every condition (steady change, perpendicularity, uniform field); the added definition of a homogeneous field is correct.
