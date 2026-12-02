VERDICT: PASS
CONTENT-HASH: 9b94a40210b9ca99

## Blocking

## Polish
- lesson.md:149 — "Kun virta on vakio, varaus on virran ja ajan kuvaajan alle jäävä pinta-ala" reads as if the area rule needed a constant current; it holds for any I(t), only Q = It needs the constant current — e.g. "Varaus on virran ja ajan kuvaajan alle jäävä pinta-ala; vakiovirralla se on suorakulmio, Q = It."
- lesson.md:348 — the 7,6 Wh rests on the simulation's cell model (E rising linearly 3,40 → 4,20 V, mean 3,80 V), which the theory text does not state; half a sentence ("kun lähdejännite kasvaa tasaisesti 3,40 V:sta 4,20 V:iin") would let the reader check it.
- inquiry.json virhe, third option feedback — "noin 15 %": leaving R_s out changes the current 4,0 → 4,57 A, i.e. about 14 %.
- lesson.md:212 — the MAFY name "sähkökentän tekemä työ" over W = UQ used as a battery's stored energy; correct by the MAFY-name rule, but the paragraph should keep saying that U is the nominal voltage (it does at :214; fine as is).

## Checked
- Recomputed all lesson-answers.py numbers in one script with my own model (Euler integration of dq/dt = (U_lat − E)/(R + R_s), E = 3,40 V + 0,40 V/Ah · q; energies ∫U dq and ∫E dq): koe-1 I/E/soc at 0–1,5 h, koe-2 currents (−0,88…1,12 A), koe-3 t_full/W_lat/η (2,01/1,37/0,87 h; 86/83/76 %), full charge 9,0/7,6/1,12/0,28 Wh, η 84 %; all agree.
- Worked example (2,0 A, 3,90 V, check from charger side, 16,8 A), Etsi virhe (4,0 A vs 35 A), siirto (1,68; mistakes 2,5/2,4/1,75 distinct), tarkistus-2 (6,0 A; 48 and 7,2 A; 12,9 V both ways), kertaus, exit ticket (9000 C), photo caption (222 Wh), 19,3 Wh, 37 vs 45,6 Wh, 12 : 3,7 = 3,24.
- Voltage-law sign convention, U = E + R_s I charging vs E − R_s I discharging, current direction through the battery, U_lat > E condition and no-diode reversal: consistent across theory, summary, glossary, predictions, feedback, checks, sim boxes.
- Every prediction/check has exactly one correct option; each distractor's feedback names the right reason with model values.
- Experiments: each locks the other three parameters; simState has I, E, soc, tFull, Wlat, eta; koe-3 range 4,4–5,0 V fills within the locked 4,0 h.
- sim.js cell() is the same closed form as lesson-answers.py; full/empty cut-offs, discharge energies (η = 0, internal energy ∫(U−E)dq > 0) and the (t, I) graph's drop at t_full behave correctly (1280 px capture matches 2,20 A / 3,62 V).
- Model limits stated: linear E, constant-voltage charger, real Li-ion CC–CV with control electronics (theory, sim model box, conclusion model answer); hook's slowing explained without a wrong picture.
- Figures to scale: capacity graph (77,5 px/h, 285 px/A), potential graph (≈40,7 px/V: 4,5/3,62/3,40 V), energy-flow values 9,0 = 7,6 + 1,1 + 0,3 Wh.
- Battery neutral, stores chemical energy; "sisäenergiaksi, joka siirtyy lämpönä ympäristöön"; efficiency wording per guardrails.
- Scope: within FY6 "akut ja akun latauspiiri"; the sim's exponential is not taught to the student.
