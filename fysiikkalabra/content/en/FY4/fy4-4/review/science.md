VERDICT: PASS
CONTENT-HASH: 04e94680661538ec

## Blocking

## Polish
- content/en/FY4/fy4-4/lesson.md:224 — the slab becomes "the element" twice in the reasonableness check ("the weight acts on the element downward", "when the element rises"), and the example's title says "panel" — use "slab" throughout.
- content/en/FY4/fy4-4/inquiry.json:3 — `contribution` says the law is "discovered from measurements on a cart", but the numbers are the simulation's model values, as the theory says — "from a simulated cart's model values".
- content/en/FY4/fy4-4/inquiry.json:130 — "on the right the free-body diagram" is untrue on a phone, where the diagram stands under the situation picture — name the diagram without its place.

## Checked
- Worked example, siirto, check-2, check-3, exit ticket and every listed mistake value recomputed with my own script: 1.02 m/s², 7000 N, 1.0 m/s², 1.67 m/s², factor 4; mistakes 25 200, 13 734, 1.667 and 2.333 agree.
- Simulation run in the built English page with 10 settings (each experiment's values, both directions, F = 0 and the extremes): fitted slope = F/m, v = v0 + at, signs right, no page errors; a run ends at 1.0 s or 0.1 m before the end of the track.
- Simulation code: acceleration arrow 24 px per m/s² in every run (16 px at 0.67, 144 px at 6.0); force arrows share one scale; the neglected friction and air resistance are stated.
- Experiments 1–3: everything but the varied parameter is locked; `simState` gives sumFx, m, a and v; the values quoted in the feedback appear in the runs.
- Predictions, recall, experiment 3 question, valitse, check-1: exactly one right option each; the feedback gives the right mechanism.
- Force diagrams opened (kokonaisvoima, nosturi, esimerkki, valitse a–d, siirto, check-2, malli-kirja, simulation): right forces, directions and starting points; no velocity or acceleration drawn as a force; each wrong option has one error.
- Graph points lie on a = F/m for 0.50 kg and 1.0 kg; the worked example's T and G arrows have ratio 1.10, as the forces do.
- Conditions stated where used: air resistance ignored (crane, ball, lowered crate), equal road force for both trucks, horizontal track.
- Scope: one-dimensional ΣF = ma, forces before the equation; nothing from later chapters.
- Hash the same at the start and the end.
