VERDICT: PASS
CONTENT-HASH: b25010d8bbad135d

## Blocking

## Polish
- inquiry.json:simulaatio text — "Vasemmalla on tilannekuva ... oikealla laatikon voimakuvio" holds at the wide layout only; at 390 px (review/shots/fy4-6-sim-390.png) the three panels stack (tilannekuva, voimakuvio, kuvaaja). Not a physics error, but a phone reader looks for a panel that is not there — e.g. "Tilannekuvan ja kuvaajan lisäksi näet laatikon voimakuvion mittakaavassa".

## Checked
- Read the whole packet: course goals, central contents and scope, slot, glossary, check results, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, physics guardrails, force-diagram standard.
- `git diff origin/main...HEAD -- assets/sims/fy4/fy4-6/sim.js`: only drawing changes (gradients, shadows, wall/skirting, hinge, white edges on arrows, halo on the current graph point, panel shades). `model()`, the controls, the adapter, `simState` keys and every text are unchanged.
- New `arrow()`: the tip still sits at L = |F|·S from the point of application, so the lengths stay to scale; the head is filled and solid red, components stay dashed with open heads, velocity stays thin blue beside the box in the tilannekuva, never in the voimakuvio.
- Graph markers: a filled point at rest and a ring while sliding, as before. The grey halo (alpha 22) cannot be read as a data point. The F_μ ranges (14/20/28 N) cover the model maximum (12,1/18,1/24,2 N, kumi puulla).
- One script recomputed every number with my own formulas: worked example (48,0 N; 1,48 m/s²; 4,15 m/s²; G_x 74,6 N), pred-1/johtopäätös (3,4/6,7/8,6 N; slip at 26,57°; 5,24 N), exp-1 μ0 = tan 26,5° = 0,499 and the sin/cos mistakes, exp-2 a = 3,22 m/s², interpret μ = 0,350 (F/m 3,44), siirto 20,3 N (75,8; 78,5), check-2 0,306 (0,292; 0,956), check-3 N 184, F_μ 46,1, T 113 N, exit ticket 97/589 N, figure 50/35 N. All agree with lesson-answers.py and the texts.
- voimakuvio blocks (exp-1, siirto, check-2): G, N, F_μ add to zero along both axes.
- Friction terms follow the guardrails (lepokitka ≤ μ0N, lähtökitka, liukukitka μN, no liikekitka); the N = mg cos α condition is stated in the theory, glossary, summary and misconception.
- Exactly one correct option in kertaus, pred-1, pred-2, virhe, valitse and check-1; each distractor's feedback is right.
- exp-1 locks the surface and the mass and varies α; exp-2 locks the surface and α (35° > 26,6°, so it slides) and varies m; simState gives Gx, N, Fmu and a.
- Screenshots sim-1280 and sim-390, captured after the commit: arrow lengths match the readout (G 19,6, N 19,3, F_μ 3,4 N); the box sits on the plank.
- Start and end hash were the same (b25010d8bbad135d).
