VERDICT: PASS
CONTENT-HASH: 2dcb121ee258a617

## Blocking

## Polish
- assets/sims/fy5/fy5-14/sim.js:931 — `heard()` uses the first two fronts (te = 0, 1/f0). The readout is therefore constant by construction, and koe-1's "muuttuuko f_A" cannot show a change. The physics is right. Optional: use the two latest arrivals so the constancy emerges.
- lesson.md "Oikean kaavan valinta ja oletukset" — "lähteen nopeus on pienempi kuin äänen nopeus": the receding-listener formula also needs v_H < v. Suggested wording: "nopeudet ovat pienempiä kuin äänen nopeus" (C, not blocking).
- inquiry.json siirto, Järkevyys — "noin 75 Hz": the actual rise is 77 Hz.

## Checked
- One script recomputes every number with my own formulas, side by side with lesson-answers.py, and all agree. Checked: koe-1/2 f_A, f_B, λ_A at 0/34/102 m/s; the worked example (341,1 / 285,8 / 55,3 Hz); etsi virhe (659 Hz); siirto (2076,8 Hz; every mistake value lies outside the 1 % tolerance); tarkistus-2 (342,9 m/s); kertaus (0,486 m); beats (4,0 Hz); exit (3 Hz, 438,5 Hz); λ at 20 Hz and 20 kHz.
- sim.js arrival equations derived independently for A and B in both cases. The front spacing (V ∓ v_s)T0 matches. No Doppler formula is used. simState gives fA, fB and lamA. The sliders reach the experiment values, u ≤ 150 m/s, and the reset comes before the meeting. SLOW and px/m match the model box.
- Predictions, etsi virhe, tarkistus-1 and spektri each have exactly one correct option, and their feedback numbers agree with the model.
- The Doppler derivation states its conditions (still air, collinear motion, one mover). Approach and recession are described the same way everywhere.
- Beats: formula, pitch at the mean, and the task figure (T_H = 0,25 s).
- The spectrum task figure, the sointi figure, the alueet log-scale markers and the pitkittäinen pressure/compression figure are consistent and to scale.
- Speed-of-sound table, 0,6 m/s per °C, the echo and two-microphone methods, the FFT sampling and 10 Hz resolution claims.
- Scope is within FY5. The Doppler formulas are Lisätiedoksi, and v = 2πr/T comes from FY5.
- The hash was the same at the start and at the end.
