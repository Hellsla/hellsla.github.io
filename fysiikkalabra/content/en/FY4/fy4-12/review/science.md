VERDICT: PASS
CONTENT-HASH: 815ec737781ce6a9

## Blocking

## Polish
- lesson.md:214 and inquiry.json:3 (`contribution`) — "When the one behind starts slower, the lead is greatest…" lacks the summary's condition "and eventually becomes faster"; in context the car does become faster (C) — repeat the condition.
- lesson.md:374 — "A meeting can be seen only in the (t,x) graph" is stricter than the theory, which finds the overtaking from equal areas in the (t,v) graph — e.g. "An intersection of the lines is a meeting only in the (t,x) graph".
- assets/sims/fy4/fy4-12/sim.js:168 — the code comment describing the cyclist stands above `busShape` — move it to `cycleShape`.

## Checked
- Simulation diff: only drawing changed (bus, runner, height of the runner's velocity arrow); `pos`, `vel`, `meetings`, `simState` and the adapter are unchanged.
- The new lead names the bodies rightly: cases 1–4 draw a car (A) and a cyclist (B), case 5 a bus (A) and a runner (B); it agrees with the usage box and experiment 3.
- This language's preview driven in the browser: case 1 meets at 10 s, 50 m; case 2 at 5 s, 35 m; case 3 gap 25 m at 3 s, meets at 8 s, 64 m, 16 m/s; case 4 no meeting; case 5 gap −5, 1, 1, −1.5 m at 0, 2, 6, 7 s with 0, 1, 1, 2 meetings.
- Case 5 seen at 6 s (Finnish page, 1280 px; the drawing code is shared): positions, markers and ring agree; the bus's velocity arrow is the longer (6 against 4 m/s).
- Recomputed with own formulas beside lesson-answers.py: 12 s, 36 m; 6.0 s, 36 m, 9 m; 8.0 s, 64 m, second root −2.0 s; −10 s; 1.55 and 6.45 s; 8.0 s, 96 m, 24 m/s; check-2 6.0 s; the mistake values.
- Figures against the text's numbers and scales, option graphs included.
- Worked example symbolic first; straight line and constant acceleration stated.
- "Higher line = larger position" is worded as the guardrail asks.
- Each choice has one correct option and right feedback; the experiments lock the case and vary only t.
- Hash the same at the start and the end.
