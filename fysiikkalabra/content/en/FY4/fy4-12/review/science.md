VERDICT: PASS
CONTENT-HASH: e5052d2a750a67aa

## Blocking

## Polish
- lesson.md:214 and inquiry.json:3 (`contribution`) — "When the one behind starts slower, the lead is greatest…" lacks the summary's "and eventually becomes faster" (C, the context supplies it) — repeat the condition.
- lesson.md:374 — "A meeting can be seen only in the (t,x) graph" is stricter than the theory, which finds the overtaking from equal areas in the (t,v) graph — e.g. "An intersection is a meeting only in the (t,x) graph".
- inquiry.json (`simulaatio.howto`) — names the slider "Time t"; the simulation shows "Moment t" — use the same label.
- assets/sims/fy4/fy4-12/sim.js:168 — the comment about the cyclist stands above `busShape` — move it to `cycleShape`.

## Checked
- Simulation diff: only the arrows changed; lengths are now 3.6 px per m/s and 19 px per m/s², proportional to the value (the old constant offset is gone), so they agree with "the length of the arrow tells the magnitude". `pos`, `vel`, `meetings`, `simState` and the adapter are unchanged.
- This language's preview driven at 1280 px: case 1 meets at 10 s, 50 m; case 2 at 5 s, 35 m; case 3 gap 16, 25, 0 m at 0, 3, 8 s, meeting at 64 m with 16 and 6 m/s; case 4 no meeting; case 5 gap −5, 1, 1, −1.5 m at 0, 2, 6, 7 s with 0, 1, 1, 2 meetings.
- Recomputed with own formulas: 12 s, 36 m; 6.0 s, 36 m; 8.0 s and −2.0 s, 64 m; 10 s, 50 m; −10 s; 1.55 and 6.45 s; 8.0 s, 24 m/s; check-2 6.0 s; the mistake values.
- Read in full: lesson text, inquiry.json, exit ticket, lesson-answers.py, sim.js. Figures judged from labels and descriptions, not looked at as pictures.
- Worked example symbolic first; straight line and constant acceleration stated; "higher line = larger position" as the guardrail asks.
- Each choice has one correct option and right feedback; the experiments lock the case and vary only t.
- Hash the same at the start and the end.
- Screen captures seen: case 3 at 8 s at 1280 px; markers, ring, arrows and readout agree.
