VERDICT: PASS
CONTENT-HASH: 8a16a3650b97c396

## Blocking

## Polish
- inquiry.json:27 (`pr-paikka`) — "Matka on auton siirtymä" reads as a definition, while fy4-1 keeps distance and displacement apart; here they are equal because the car moves only forward (C) — ask for the siirtymä, or give that reason.
- lesson.md:214 and inquiry.json:3 (`contribution`) — "Kun takana oleva lähtee hitaampana, etumatka on suurimmillaan…" lacks the summary's "ja tulee lopulta nopeammaksi" (C) — repeat the condition.
- lesson.md:376 — "Kohtaamisen näkee vain (t,x)-kuvaajasta" is stricter than the theory, which finds the overtaking from equal areas in the (t,v) graph — e.g. "Leikkauspiste on kohtaaminen vain (t,x)-kuvaajassa".
- inquiry.json (`check-2.solution`) — "Siksi 30 m kuluu ajassa 6,0 s" is unclear — "Siksi 30 metrin välimatka kuluu umpeen ajassa 6,0 s".
- assets/sims/fy4/fy4-12/sim.js:168 — the comment about the cyclist stands above `busShape` — move it to `cycleShape`.

## Checked
- Simulation diff: only the arrows changed; lengths are now 3.6 px per m/s and 19 px per m/s², proportional to the value (the old constant offset is gone), so they agree with "the length of the arrow tells the magnitude". `pos`, `vel`, `meetings`, `simState` and the adapter are unchanged.
- This language's preview driven at 1280 px: case 1 meets at 10 s, 50 m; case 2 at 5 s, 35 m; case 3 gap 16, 25, 0 m at 0, 3, 8 s, meeting at 64 m with 16 and 6 m/s; case 4 no meeting; case 5 gap −5, 1, 1, −1.5 m at 0, 2, 6, 7 s with 0, 1, 1, 2 meetings.
- Recomputed with own formulas: 12 s, 36 m; 6.0 s, 36 m; 8.0 s and −2.0 s, 64 m; 10 s, 50 m; −10 s; 1.55 and 6.45 s; 8.0 s, 24 m/s; check-2 6.0 s; the mistake values.
- Read in full: lesson text, inquiry.json, exit ticket, lesson-answers.py, sim.js. Figures judged from labels and descriptions, not looked at as pictures.
- Worked example symbolic first; straight line and constant acceleration stated; "higher line = larger position" as the guardrail asks.
- Each choice has one correct option and right feedback; the experiments lock the case and vary only t.
- Hash the same at the start and the end.
- Screen captures seen: case 5 at 6 s at 390 px; positions, ring, arrows and readout agree.
