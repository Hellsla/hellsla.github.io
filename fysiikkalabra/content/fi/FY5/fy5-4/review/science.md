VERDICT: FAIL
CONTENT-HASH: 0d071886b61840ef

## Blocking
- **A (assessment)** `inquiry.json:193` (exp-1 question, answer 19.81 m/s, tolerance 0.02) — the accepted band is 19.41–20.21 m/s, so the answer **20 m/s** is marked correct. That is the one table speed at which the prompt itself says the grip does *not* hold, and the solution says "taulukon nopeus 20 m/s ylittää sen". A student who copies the number from the prompt without calculating is told it is right. A smaller tolerance does not help: the page accepts at least ±2 %. — Fix: move the limit away from the table speeds. For example, ask for the limit on wet asphalt (μ₀ = 0.50, r = 50 m): v = √(0.50 · 9.81 m/s² · 50 m) = 15.66 m/s, band 15.35–15.97, so 15 and 20 are both rejected. Change with it the prompt, hints, mistakes (no μ₀: 22.15; v²: 245.3), the solution with its force diagram (F_mu = 0.50 · 14715 N = 7358 N), the rounding sentence, the reasonableness check, and lesson-answers.py.

## Polish
None.

## Checked
- Read: the whole packet (lesson.md, inquiry.json, lesson-answers.py, exit ticket, sim-spec, sim.js, guardrails, force-diagram rules).
- Looked at: 14 figure captures and the simulation at 1280 and 390 px. The exercise set was not judged.
- Recalculated: exp-1 19.81 by script; the example 6.0 kN and μ₀ 0.51, siirto 15.34 m/s, check-2 148 N and check-3 0.765 N by hand.
- Accepted bands of all three numeric tasks against the listed mistakes: none inside. The only obvious wrong value inside is the 20 m/s above.
- Figure 3: Δv = v₂ − v₁ points to the centre. Figure 5: 2 and 8 m/s² at 10 and 20 m/s with r = 50 m.
- Force diagrams: friction towards the centre, N < G on the crest, N > G in the dip; acceleration drawn apart from the forces; the wrong options differ by the intended error only.
- Simulation: F = mv²/r and μ₀mg agree with the readouts (6.75 kN and 11.77 kN at 15 m/s); the slide limits are stated.
- Experiments: each locks everything except its varied quantity.
