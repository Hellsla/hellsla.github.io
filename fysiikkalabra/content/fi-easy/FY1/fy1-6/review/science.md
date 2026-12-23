VERDICT: FAIL
CONTENT-HASH: 6f43fd0896f4891b

## Blocking
- inquiry.json:527 — **A**, `check-2`, feedback for the mistake value 11.0: "Jaoit suoraan luvulla $108$ etkä muuntanut …" names the wrong operation. 11.0 comes from 108 / 9.81, so the student divided 108 **by g**; dividing by 108 would give 9.81 / 108 = 0.091. The rest of the feedback (missing conversion) is right — "Jaoit luvun $108$ suoraan luvulla $g$ etkä muuntanut nopeutta yksikköön …".

## Polish
- inquiry.json:185 (`exp-2`, `exp-3`) — *Pudota*/*Drop* still runs while $t$ is locked, and a row recorded mid-fall is accepted with the speeds of another moment (e.g. 15 m/s at 1.5 s), with no $t$ column to show it. The clock does stop at the locked $t$ in the end — tell the student to record only when the clock has stopped.
- lesson.md:71 — "Kappale lähtee levosta. Silloin …" states the start from rest as a fact; the Finnish original has it as a condition — "Kun kappale lähtee levosta, nopeuden muutos hetkeen $t$ mennessä on …".

## Checked
- All lesson, inquiry and exit-ticket numbers recomputed in one script: 14.715 m/s and 52.97 km/h; 9.81 m/s²; 11.1 m/s; 3.058 s; 4.86 m/s, 29.4 m/s and ratio 6.06; hammer 1.08 m/s. All agree.
- Mistake values: 19.6, 29.4, 22.2, 3.7, 30, 0.327 and 0.1 match their feedback; only 11.0 does not.
- Example data: fit through the origin 9.78 m/s², drawn line 9.81 m/s², deviations at most 0.04 m/s.
- Air model against my own RK4 integration at 4.0 s: 10.5, 27.5 and 37.5 m/s for 0.1, 1 and 10 kg; the fall stays under 80 m.
- Changed simulation code, run in the browser on this language's page: with $t$ locked at 3 s or 4 s the replay ends exactly there; unlocked it runs to 4 s; $v = gt$ holds at every sampled step in a vacuum.
- Experiments 1–3: starting state, locked parameters and measured keys give the stated values at the suggested settings.
- Figures: fall distances 4.9, 14.7 and 24.5 m, equal heights and arrows for 1 kg and 5 kg, slope 9.8 m/s².
- Conditions (no air resistance, start from rest, same size and speed) are stated where used; scope stays inside FY1.
- One correct option in each choice task; other distractors' feedback is right.
- Hash unchanged at start and end.
