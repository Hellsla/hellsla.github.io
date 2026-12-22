VERDICT: PASS
CONTENT-HASH: 230780a5ad8778eb

## Blocking

## Polish
- inquiry.json:pohdi — the question asks whether the child and the father swing in step on equally long chains. They do only approximately, because a person on a swing is not a point mass (the centre of mass sits at a different height). — Add "kun keinujaa voi pitää pistemäisenä", or say "lähes samassa tahdissa".
- inquiry.json:virhe, the distractor "Kulma olisi pitänyt ottaa huomioon" — the feedback says "tehtävän heiluri heilahtaa tavallisesti", but the prompt never says the swings are small. — Add "pienin heilahduksin" to the prompt, or say in the feedback that the angle changes T by at most a few per cent, so it cannot turn 1,8 s into 22 s.
- lesson.md, Vaimeneminen — in a pendulum clock the weight or spring feeds in energy mainly so that the clock keeps running at all. A steady amplitude follows from that. The text puts accuracy first. — Optional reorder (C).

## Checked
- One script recomputed every number: koe-1…koe-5 (spring T 0,993/1,987 s, v_max 0,316/0,632 m/s; exact pendulum T from the elliptic integral and from my own Verlet copy of the sim's `measure()`: 2,007/2,010/2,021/2,069/2,153 s, l = 0,25 m: 1,005 s), the T:T₀ table, both pysähdy answers, the worked example (24,7 N/m, check 0,795 s), mittaus (2,004 s, ±0,02 s), g (9,83, range 9,64–10,03, both mistake values), siirto (73,8 kg and all three mistake values), tarkistus-2 (61,7 N/m; 246,7; 24,7), virhe (22,0 vs 1,79 s) and the koe-3 energies. All agree with the lesson.
- The figure numbers check out. The energy graph is to scale (E = 0,10 J; E_p = 0,025 J at 5 cm). The x(t) figure shows 2,5 periods. kuvaaja-k has its peaks at 0, 0,4 and 0,8 s with A = 3 cm. The decay envelope shrinks by a constant ratio (≈0,70) and the period stays the same.
- The pendulum force diagram at the extreme position is right. The angle is 35°, G_n and G_t are perpendicular, G_t is about G sin α and points towards equilibrium, S equals G_n, and no velocity is drawn as a force.
- The spring diagram is right: F and a point towards equilibrium at ±A, v is largest at x = 0, and F = a = 0 there.
- The sim's physics is right. It uses a = −(k/m)x and the exact α'' = −(g/l) sin α. T is measured from the integrated motion. Pendulum v_max = lω, a_n = lω², E_p = mgl(1−cos α₀). It counts a period at the release-side extreme.
- The experiments isolate their variables. Each one locks the right parameters, its initial values lie within the slider ranges, and simState carries T, vmax and E.
- Every choice item has exactly one correct option, and its feedback states the right physics (kertaus, ennuste-1/2, koe-2, epävarmuus, virhe, tarkistus-1).
- Scope: no ω or rad/s for circular motion. Radians appear only in the small-angle step.
- The measurement wording follows the guardrails: hand timing ±0,2 s versus the 0,01 s resolution, and half the range used only as a scatter estimate.
- The model, explain answers and exit ticket match the theory and the sim's values, which are labelled as model values. Hash 230780a5ad8778eb at the start and at the end.
