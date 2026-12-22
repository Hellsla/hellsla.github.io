VERDICT: PASS
CONTENT-HASH: cedef3e89096662a

## Blocking

## Polish
- lesson.md:354 — "On wet asphalt, where the coefficient can be about 0.5, the grip is at its limit": 0.50 is just below the 0.51 needed, so in this model the grip just fails — write "not quite enough" or "just fails".
- inquiry.json exp-1 solution (voimakuvio) — the centre of the bend is drawn on the right, while the simulation's diagram the student just used has it on the left. Not wrong, but matching it would help the student.
- lessons/FY5/fy5-4/lesson-answers.py:913 — the comment "N taken as 2G" does not describe the mistake 10.85 m/s (net force taken as mg) that the inquiry feedback names; only the comment is wrong.
- sim.js diagram() — the friction arrow runs along the road's surface line from the bottom corner, so at low speeds it is hard to see against the hatching (for the visual reviewer).

## Checked
- All lesson and inquiry numbers recomputed in one script with my own formulas, and every one matches lesson-answers.py: worked example 15 m/s, 6000 N, μ0 ≥ 0.5097 → 0.51 (rounded up, the safe side); pred-1 3.0 kN → 12 kN against 11.77 kN; pred-3 ratio 0.920; exp-1 √(μ0gr) = 19.81 m/s (19.8 m/s and 71 km/h both rounded down for a maximum) and its mistakes 22.15 and 392.4; siirto √(2gr) = 15.34 m/s and its mistakes 18.79 and 10.85; check-2 148 N and its mistakes 47.1 and 294.3; check-3 T = 0.765 N, N = 1.67 N.
- Graph "kuvaaja" checked point by point against the axes (2, 8, 18 and 4, 9 m/s²): it is to scale, as its label says.
- Definitions: centripetal or normal acceleration, centripetal force as a net force (not a force of its own), static friction ≤ μ0N, and "maximum (fully developed) static friction" named where it is introduced, as the guardrails require.
- Causality: why the change of velocity points inwards (the limit of a short time interval), why the acceleration grows as v², the drift outwards explained without any outward force, the centrifugal force only as a fictitious force in a rotating frame.
- Crest and dip: G − N and N − G as m v²/r, the condition for leaving the road, the exit ticket's N = m(g − v²/r).
- Free-body diagrams: kaarre, esimerkki, nyppyla, the virhe figure (F_cf upward, N < G), valitse a–d (each wrong diagram has exactly one error: N = G, N < G, or an added F_cf), the check-1 options, and check-3's rubric and model answer (three forces, no centripetal arrow).
- Simulation: implements a_n = v²/r, N = mg and F_μ = min(m v²/r, μ0mg). When the grip fails it turns at μ0g/v, a circle of radius v²/(μ0g). At r = 50 m the furthest point of that circle is 109 m at 25 m/s, so the car leaves the asphalt, and 52 m just over the limit, so it stays on it, as sim-spec says. The limits of the model are stated in its box.
- Experiments: exp-1 locks r, m and the surface and varies v; exp-2 locks r, v and the surface and varies m. The simState keys an, Ftarve, Fmax and pito exist and have the right values at those settings.
- Every choice item has exactly one correct option, and each distractor's feedback says correctly why it is wrong.
- Scope: within FY5 "tasainen ympyräliike ja normaalikiihtyvyys"; no ω, no rotational dynamics.
