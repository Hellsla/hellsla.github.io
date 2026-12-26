VERDICT: PASS
CONTENT-HASH: bd6d5bf6d1e565bb

## Blocking
None.

## Polish
- inquiry.json:349 (siirto, Järkevyys) — the arm ratio explains only a factor 1.67, the result is 1.83 times the diver's weight — add that the board's own weight turns it the same way.
- lesson.md:12 — "kaksi yhtä suurta ja vastakkaista voimaa": the ruler's weight and the table's support also act and cancel — add "pöydän pinnan suunnassa".
- Option figures of ennuste-1 (opt-equal, opt-moved, opt-far, opt-both) — the arrow of G starts at the plank's lower face, the lesson teaches the centre of mass — start it at the dot (shared figures).

## Checked
- Full review: lesson, inquiry, exit ticket and simulation code read.
- The round 1 blocking item is fixed. New feedback (ennuste-2): about support 2 the plank's weight gives 196.2 Nm; the 40 kg box gives 157, 196.2 and 235 Nm at 3.4, 3.5 and 3.6 m, so beyond 3.5 m the box's moment is the greater one and the plank tips.
- Recomputed with own formulas: log 196.2 and 392.4 N; board 1079.1 N, N = 1962 N; seesaw 294.3 N; mistakes 1962, 981, 883, 188, 235; recall 40 and 62.5 Nm.
- Koe 1: 98.1/98.1, 78.5/117.7, 49.1/147.2 N. Koe 2: N1 = 47.1 N at 3.2 m, 0 at 3.5 m, −15.7 N at 3.6 m.
- sim.js run in Node with p5 stubbed, all 53 428 slider and mass settings: both equilibrium conditions hold and the plank tips exactly when x_pp is outside the supports.
- Experiments lock every parameter except the varied one; the measured keys exist in simState; the model's limits are stated.
- Captures opened: simulation, options, pari, kaatuu, komponentit, lankku, hirsi, virhe, lauta. Forces, directions and proportions right; virhe holds only its intended error. The model diagrams of the board and the seesaw were judged from their drawing code.
- Tipping figure: tan 30° = 0.577 lies between b/h = 0.375 and 1.0; friction and other forces stated.
- One correct option in every choice; hints, model answers, criteria, summary and exit ticket agree with the theory.
- Hash the same at the start and the end.
