VERDICT: PASS
CONTENT-HASH: 58207f0458085430

## Blocking

## Polish
- lesson.md:17, exit-ticket.json:8 — "each shape has its own energy" can be read as different energies for 2s and 2p, which in hydrogen are equal (as the Formula section says). This is C-level. Fix: "each allowed shape has a definite energy".
- assets/sims/fy8/fy8-5/sim.js:199 — the scale-bar label is hard-coded `0{,}1`, so the English page shows "0,1 nm". Fix: use `tx(0.1, 1)`.

## Checked
- Recomputed in one script: the worked example gives ΔE = 1.8889 eV and λ = 656.47 nm, so 656 nm. tarkistus-3 is 10.2 eV, and its mistakes 17.0 and 3.4 are right. siirto is 2700 (σ ≈ 39), virhe is 18, and the table's n² and 2n² are right.
- Sim sampling is correct: 1s Γ(3, ½), 2p Γ(5, 1) with μ = ∛(2u−1), 2s by inverse CDF. The histogram norms 1/4, 8 and 24 are right.
- Boundaries match the analytic results. 1s R90 is 0.140 nm (exact 0.1408). The 2s boundary is 0.483 nm, with a gap at 0.096–0.118 nm. The 2p boundary is 0.483 nm.
- I ported the sim's random generator for seeds 1–4. With N = 10 the hits inside are 8, 9, 9, 10; with N = 1000 they are 918, 901, 908, 903 (82 outside). Every number in the ennuste-1 feedback is a real model value, and sim-1280.png agrees.
- Histogram peaks are 0.05, 0.27 and 0.23 nm against theory 0.053, 0.277 and 0.212 nm. This supports ennuste-2 and the "0.2–0.3 nm" claim. P(r > 0.2 nm) for 1s is 1.9 %.
- The cloud figure is to scale: the circle is 0.141 nm, there are 902 blue and 98 grey dots, and no blue dot lies outside the circle. The grey dots inside it come from the projection, and the text says so. The levels figure is to scale.
- koe-1 and koe-2 each vary one parameter and lock the others. The keys they measure are in simState, and reset sets seed = 1.
- Each choice item has exactly one correct option, and every distractor's feedback gives the right reason.
- Model limits are stated, and the sim's numbers are called model values. The scope is right: qualitative wave model, E_n given, no Schrödinger equation or de Broglie.
- Exit ticket: N is 1s² 2s² 2p³, and the filling order is right.
