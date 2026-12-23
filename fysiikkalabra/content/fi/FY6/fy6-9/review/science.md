VERDICT: PASS
CONTENT-HASH: 0db065f77da11820

## Blocking

## Polish
- lesson.md "Energia latauksessa" (9,0 / 7,6 Wh, 84 %) — the 7,6 Wh rests on the sim model's source voltage rising linearly from 3,40 V to 4,20 V (mean 3,80 V), which the theory text does not state — add "kun lähdejännite kasvaa tasaisesti 3,40 V:sta 4,20 V:iin".
- inquiry.json ennuste-2, correct option's feedback "ja varaustaso laskee" — koe-2 locks t = 0, so the student never sees the level fall in that experiment — write "varaustaso alkaisi laskea".
- lesson.md "Akun kapasiteetti", "Kun virta on vakio, varaus on … pinta-ala" — this reads as if the area rule needed a constant current; only Q = It needs one — e.g. "vakiovirralla pinta-ala on suorakulmio, Q = It".
- inquiry.json virhe, third option's feedback "noin 15 %" — 4,57 A : 4,0 A gives about 14 %.

## Checked
- Recomputed every number in one script with my own model (closed-form x(t), stored energy by numerically integrating E dQ): koe-1 (2,2 / 1,47 / 0,99 / 0,66 A; E 3,40 / 3,76 / 4,01 / 4,17 V; soc 0 / 45 / 76 / 96 %), koe-2 (−0,88 / −0,08 / 0,32 / 1,12 A), koe-3 (t_full 2,01 / 1,37 / 0,87 h; η 86 / 83 / 76 %), the full charge (9,0 / 7,6 / 1,12 / 0,28 Wh, 84 %). All agree with lesson-answers.py and the text.
- Worked example (2,0 A, 3,90 V both ways, 16,8 A), virhe (4,0 A), siirto 1,68 (its mistakes 2,5 / 2,4 / 1,75 are distinct), tarkistus-2 (6,0 / 48 / 7,2 A; 12,9 V), kertaus, exit ticket 9000 C, caption 222 Wh, 19,3 Wh, 37 against 45,6 Wh, 12 : 3,7 = 3,24.
- Signs and direction: when charging, current runs + to − inside the battery and U = E + R_s·I; when discharging, U = E − R_s·I. The U_lat > E condition and the reversal without a diode say the same in the theory, summary, glossary, predictions, checks and sim boxes. Diagram arrows and plate polarity are correct (fig-2 capture, latauspiiri SVG).
- Both graphs are to scale: the potential graph (about 40,7 px/V) puts 4,5 V, 3,62 V and 3,40 V right; the capacity graph shows 0,50 A × 4,0 h correctly. In the energy flow, 9,0 = 7,6 + 1,1 + 0,3 Wh.
- sim.js `cell()` uses the same closed form as lesson-answers.py, including the full and empty cut-offs and the discharge down to E = U_lat. The 1280 px capture shows 2,20 A and 3,62 V, and the current drops to zero at t_full.
- Experiments: each changes one parameter and locks the other three, with initial values inside the slider ranges. simState has I, E, soc, tFull, Wlat and eta. In koe-3 every charger voltage fills the cell within the locked 4,0 h.
- Model limits are stated (linear E, constant-voltage charger, real Li-ion constant-current then constant-voltage charging) in the theory, summary, sim box and model answer.
- Every choice item has exactly one correct option, and each distractor's feedback gives the actual reason it is wrong.
- Guardrails: the battery is neutral and stores chemical energy; "sisäenergiaksi, joka siirtyy lämpönä ympäristöön"; the efficiency-limit wording. Scope fits FY6 "akut ja latauspiiri" with Ah and Wh.
