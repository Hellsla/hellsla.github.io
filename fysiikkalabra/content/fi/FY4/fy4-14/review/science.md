VERDICT: PASS
CONTENT-HASH: e2140c11b33d3d70

## Blocking

## Polish
- assets/sims/fy4/fy4-14/sim.js:170 (howto: inquiry.json:140) — the acceleration arrow is capped at about 40 m/s² with no break mark; head down with the canopy opening (80 kg) the acceleration was −52.9 m/s² but the arrow was drawn as 40.6, and the peak is about 74 m/s². The howto mentions cutting only for force arrows — add the same break mark, or say in the howto that a long acceleration arrow is cut too.
- lesson.md:27, lesson.md:130 — the aria-labels say the whole figure is "mittakaavassa", but only the force arrows are: the acceleration arrows have a constant offset (figure ylos: 59 and 40 units for 13.8 and 5.8 m/s²) — write "voimat mittakaavassa", as in the figure varjo.
- lessons/FY4/fy4-14/figures.py:356 — the option curve "pred-peak" ends in a vertical drop to zero (the function returns 0 at x = 1) — end the curve at its smooth value, as the description says ("lähes nollaan").

## Checked
- Own RK4 integration: 47.6 / 54.9 / 61.4 m/s belly down, 88.6 m/s head down, 5.1 m/s under the canopy; peak F_v 3.92 kN = 5.0 G (80 kg); all masses 4.6–5.3 G belly down, 8.0–9.1 G head down.
- Simulation run in the browser for six settings: same values, F_v = G at the end, v always positive (down), experiments isolate their varied parameter.
- Worked example: G = 833.85 N, a = −18.4 m/s² (up), ratio 2.88; signs, rounding and check right.
- siirto 303.875 N and its four mistakes (368, 573, 672, 736 N); check-2 627.84 N, mistake 352, speed ratio 1/8.9.
- Graph vt: both curves and the free-fall line recomputed at 5, 10 and 20 s, to scale.
- Force diagrams against the checklist: pudotus, ylos, varjo, esimerkki, valitse a–d, check-1 options, malli-alas (from its code); directions, lengths, application points, one error per wrong option.
- Choices: one correct option each, feedback physics right.
- Conditions stated: still air, speed relative to the air, constant density, buoyancy neglected, same size and shape.
- Exit ticket, explain models and summary agree with the theory; F_v = kv² stays a model assumption, inside the FY4 scope.
