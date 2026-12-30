VERDICT: PASS
CONTENT-HASH: f55fd638671e14f8

## Blocking
None.

## Polish
- inquiry.json:395 (siirto, Järkevyys) — (15,3 m/s)²/12,0 m is 19,5 m/s², not 19,6; the unrounded 15,34 m/s gives 19,6 = 2g — substitute 15,34 m/s.
- lesson.md:43 — "Narun päässä pyörivässä kivessä keskeisvoiman tuottaa narun jännitysvoima" is exact only on a smooth horizontal surface; in the air only the horizontal component points to the centre — name the surface.
- inquiry.json:193 (Koe 1, question) — the ±2 % tolerance accepts 15,7 m/s, which the solution calls too great; the solution corrects it.

## Checked
- Full review: lesson.md, inquiry.json, exit-ticket.json, key concepts, sim.js. Hash the same at the start and the end.
- Script comparison with the Finnish version (hash 6517a41a324c6754, science PASS): every number and formula in the lesson and inquiry.json is the same; the lesson figures' code is identical.
- Recomputed: 6000 N, 0,5097, graph 2/8/18/4 m/s², 15,66 (22,15; 245,25), 15,34 (18,79; 10,85) m/s, 148,0 N (47,12; 294,3), 0,765 and 1,67 N, ratio 0,920.
- Limit rounded down: 7301 N needed at 15,6 m/s, 7395 N at 15,7, 7357,5 N available.
- Simulation run in the browser on the Finnish slide page (same sim.js): dry 15 m/s holds, 20 slides but stays on the asphalt, 25 runs off; wet 15 holds, 16 slides.
- Changed readout: when the grip fails, v²/r is called "radalla tarvittava kiihtyvyys" and simState's a is μ₀g; the string exists in this language. The Koe 1 column and the calculation box agree.
- Changed texts right: friction perpendicular to the velocity in the slide; N cannot be negative on the crest; ΣF = mv²/r limited to uniform circular motion.
- Force diagrams viewed (kaarre, nyppyla, esimerkki, virhe, valitse a–d): right forces and directions, each wrong one with one error. The puck model and check-1's option figures were not rendered.
- Keskeisvoima is a sum of real forces and keskipakoisvoima only a näennäisvoima everywhere.
- One correct option in each choice; distractor feedback right.
