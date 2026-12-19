VERDICT: PASS
CONTENT-HASH: b3398921a8aaa1ca

## Blocking

## Polish
- inquiry.json:343 (siirto, mistake 6378) — the task asks about the force, the feedback argues with $g \propto \tfrac{1}{r^2}$ — write $F \propto \tfrac{1}{r^2}$ to match the task and its solution.
- assets/sims/fy5/fy5-5/sim.js:1039 — the force arrowhead now has a 1,3 px dark mitred outline, so the drawn tip sits about 1–2 px past the scaled length — negligible at 52–130 px arrows; keep it or use a round join if exact arrow lengths matter.

## Checked
- The sim.js diff since 0440f38 changes only drawing: backdrop gradient with dust clouds, star glints, rock shading, crater rims, terminator, dark arrow rims, graph paper. `model()`, `radius()`, `unit()`, `record()`, `state()`/`simState` keys, slider ranges, adapter and readout are unchanged.
- Sim physics: $F=\gamma m_1 m_2/r^2$ on both bodies, $a_i=F/m_i$; graph $F_\max$ at $r=2$ m right; spheres to scale (10 t: 0,93 m = 37 px, 1 t: 0,43 m) and never overlap ($R_1+R_2 \le 1{,}85\,\text{m} < 2\,\text{m}$); the 0,3 mm per minute claim recomputed (0,300 mm).
- Screenshots at 390 and 1280 px: arrow lengths match the 50 µN and 20 nm/s² scale bars (83,4 µN = 83 px, 41,7 nm/s² = 104 px); the new shading does not hide arrows, labels or the distance bar, and suggests no motion or extra bodies.
- I recomputed every lesson and inquiry number in one script with my own formulas, and all agree with lesson-answers.py: 0,28 µN, 686 N, 3·10⁻²⁵ m/s², example 1,99·10²⁰ N (estimate 1,8·10²⁰), Moon 2,70·10⁻³ m/s², table g (1,62/3,71/9,80/24,8/274), 8,93 m/s² at 300 km, wrong 4430, experiments 83,4/250/417 µN, 8,34/41,7 nm/s², 1670/742/417/185/104/82,4/66,7 µN, ratio 4,01, $Fr^2$ = 6674.
- Kuukoe 2,724 vs 2,698 mm/s², and its two mistake values match a km distance and a missed mm conversion; siirto 2642 → 2640 km; check 2 gives 9,0 N, with mistakes 18 and 144; check 1 gives 130 N vs 785 N.
- Predictions: exactly one correct option each, and each distractor's feedback is right. Koe 1 locks $m_1$ and $r$, and koe 2 locks both masses, so each isolates its varied parameter, and simState gives F1, F2, a1 and a2.
- Shell theorem conditions are stated; a lesson box says $g$ is not core content; the 9,80 vs 9,81 values are explained.
- Exit ticket, explain model answers and the summary say the same as the theory. Gravitation scope matches FY5, with no ω.
- Hash b3398921a8aaa1ca at the start and at the end.
