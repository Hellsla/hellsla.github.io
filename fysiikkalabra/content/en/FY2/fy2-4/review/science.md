VERDICT: PASS
CONTENT-HASH: d29a5829c1127eab

## Blocking

## Polish
- lesson.md Key idea, Summary, exit ticket, pair aria-label — "becomes heat"/"losses are usually heat" sits beside "thermal energy" (ennuste-2, sim model box); FY2 allows the simple form, but "becomes thermal energy" would match the Finnish "lämpöenergia" and avoid the FY3 "into heat" pattern (C).
- inquiry.json check-patteri, third option feedback — "the warming of the heater and its wires is useful": true for the parts inside the room; "the wires in the room" fixes the boundary (C).

## Checked
- Hash d29a5829c1127eab at the start and the end.
- Recomputed in one script with my own formulas all 29 lesson-answers.py values (figures 5/95 J, 60/57 W, 10/7 W; example 360/324/36 kJ; retrieval 1800 J; koe-1 600/150/450 kJ, 75 %; ennuste-2 2/38 W; koe-2 400/20, 800/40 J; transfer 250 W, mistakes 1250 and 15 000 W; motor 80 %, mistakes 20 and 125 %; Sankey 80 %), the distractor numbers and the exit ticket: all agree, and every number token in lesson.md, inquiry.json and exit-ticket.json equals the Finnish version (lesson.md differs only in label box widths).
- inquiry.json matches the Finnish one activity by activity: same correct options, answers, tolerances, mistakes, experiment initial values, locks and varied parameter; exactly one correct option everywhere, every distractor feedback right.
- η = E_a/E_o = P_a/P_o with the steady-power condition where the time cancels; E_o = E_a + E_h; the efficiency-limit wording; resistance heater ≈ 100 %; petrol-engine load dependence and the visible-radiation simplification stated; scope stays in FY2.
- Worked example: seven stages, symbolic first, 2 s.f. justified, real check.
- koe-1/koe-2 isolate t with device and P_o locked; simState gives Eo, Ea, Eh; sim.js implements P_a = ηP_o, E = Pt, arrows to scale; the lang strings of the sim say the same.
