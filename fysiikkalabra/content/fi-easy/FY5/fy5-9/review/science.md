VERDICT: PASS
CONTENT-HASH: 23608905e7361515

## Blocking

## Polish
- assets/sims/fy5/fy5-9/sim.js:1418 — at 1280 px (review/shots/fy5-9-sim-1280.png) the counter `n = 0` at the graph's top right is clipped by the panel edge — move it in by a few px or right-align it inside `G.x + G.w - 18`.
- inquiry.json tarkistus-1 feedback — "$\sqrt{6} \approx 2{,}4$-kertaiseksi": √6 = 2,45; "noin 2,4" is fine, "noin 2,5" or "2,45" reads more exactly — optional.

## Checked
- One independent script (own RK4 for α'' = −(g/l) sin α, own spring formulas) recomputed every number: ennuste/koe values 0,993 s, v_max 0,316/0,632 m/s, E 0,025/0,100 J, 1,987 s, pendulum 2,007/2,010/2,021/2,069/2,153 s, 1,005 s at 0,25 m, ratio table 1,002/1,008/1,031/1,073, E 14,9/149 mJ and 18,7 mJ (sim shot); all agree with lesson.md, inquiry.json and lesson-answers.py.
- Worked example k = 4π²m/T² = 24,7 N/m, symbolic first, units and 3 s.f. justified; reasonableness check (25 N/m → 0,795 s) is real. Pysähdy boxes 0,49 s and 2,06 s right.
- Mittaus: mean 20,04 s, T = 2,004 s, ΔT = 0,02 s, half range 0,165 s called scatter not uncertainty of the mean (guardrail); g = 9,830 m/s², bounds 9,64/10,03, ±0,2 m/s², 2 s.f.; mistakes 20,04, 4,008, 0,0983, 19,7 right.
- Siirto 73,76 kg (mistakes 83,8, 8366, 40,5); tarkistus-2 61,7 → 62 N/m read off the figure (peaks 0, 0,40, 0,80 s; mistakes 246,7, 24,7); Etsi virhe 22 vs 1,79 s, unit argument right.
- Every choice item has exactly one correct option; each distractor's feedback names the actual error (kertaus vertical spring: net of spring force and weight, correct).
- Figures: heiluri force diagram (35°, S = G_n, G_t = G sin α, G_t ⊥ string, lengths consistent, no velocity drawn as force); energy graph to scale (0,10 J, 0,025 J at 5 cm); x(t) and damped curves (constant period, exponential envelope).
- Conditions stated where used: frictionless track, point mass/massless string/no air, small swings for T = 2π√(l/g), large-angle growth explained by sin α < α; vertical spring case justified; damping as energy to internal energy (guardrail wording).
- Sim: velocity Verlet with h ≤ T/400, T measured from the integrated motion (release-side turning points, interpolated), not from a formula; vmax and E formulas right; pendulum a = tangential −g sin α plus centripetal lω², directions right; arrow scaling stated in howto.
- Experiments: each locks the other parameters and varies one; initial values lie on slider steps; simState gives T, vmax, E for every measure key.
- Scope: harmonic force, oscillation, pendulum timing within FY5 contents; no ω used.
