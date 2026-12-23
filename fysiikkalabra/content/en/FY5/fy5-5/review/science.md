VERDICT: PASS
CONTENT-HASH: cd95abbf8a7bfc62

## Blocking

## Polish
- assets/sims/fy5/fy5-5/sim.js:115,130 — the shortest arrow (8 px, 12.8 px on a phone) hides real differences on a phone: at 10 t, 2 t, 4.0 m the orange arrows are about 2.5 : 1 although a₂ : a₁ = 5; at 10 m they are equally long (6.67 and 1.33 nm/s²); in experiment 2 the red arrows at 6.0 m and 9.0 m are equal (185 and 82.4 µN). The how-to and readouts are right — use a smaller floor on the phone, or mark an arrow drawn at the floor.
- inquiry.json `simulaatio` howto — the force arrow's length depends only on r, so in experiment 1 the red arrows stay equally long while F grows from 83.4 to 417 µN; only the scale bar shows it — add "when you change a mass, read the force from the number, not from the length of the arrow".
- inquiry.json `koe-2` solution — "Two significant figures are enough, because the readings are rounded to three figures" does not justify two — say that the distances 3.0 m and 6.0 m have two figures.
- assets/sims/fy5/fy5-5/sim.js:7–9 — the header comment is out of date (forces "above the bodies", longer arrow "52–130 px") — describe the present scales.

## Checked
- All numbers of the lesson, table, worked example, inquiry.json and exit ticket recomputed with own formulas: all agree (Mars and Earth in the last digit only with the unrounded masses, as the text says).
- Graph figure: the points at 2, 4, 6, 8 and 10 m are at the right heights; planet arrows are to scale.
- Force figures: F₁ and F₂ act on different bodies, are equal and opposite; field arrows point to the centre.
- Simulation run at 390 and 1280 px in ten states: F = γm₁m₂/r², F₁ = F₂, a = F/m, Fr² constant; scale bars match the arrows above the floor.
- New arrow scale: fixed while r changes; 110, 48.9 and 12.2 px at 2, 3 and 6 m follow 1/r².
- Experiments: m₂ alone varies in the first, r alone in the second; simState gives the measured keys and the stated values.
- Every choice item has exactly one correct option; distractors and feedback are right; numeric mistakes match their causes.
- Model limits (spheres, isolation, one instant, about 0.3 mm in a minute) are stated and correct.
