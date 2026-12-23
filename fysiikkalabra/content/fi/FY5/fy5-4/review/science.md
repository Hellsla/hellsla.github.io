VERDICT: FAIL
CONTENT-HASH: e361e355a194c81b

## Blocking
- **A (assessment, limit value)** `inquiry.json:193-211` (exp-1 question: tolerance, `solution` Vastaus and Järkevyys) — the task asks for the *largest* speed at which the car still stays on the track. The exact limit is 15,660 m/s, but the solution answers "15,7 m/s … 16 m/s", both above it. At 15,7 m/s the car needs 7395 N and at 16 m/s 7680 N, while the road gives at most 7357,5 N, so at the stated answers the car slides. This breaks the guardrail "a limit value is rounded to the safe side: an 'enintään' value down", which the fy5-15 solutions already follow. The tolerance 0,025 (15,27–16,05) also marks 16 as right. — Fix: Vastaus "$15{,}6\,\text{m/s}$ eli noin $56\,\text{km/h}$; tulos pyöristetään alaspäin, koska kysytään suurinta nopeutta", without the 16 m/s sentence; the check with 15,6 m/s: about 7,3 kN, just below the lähtökitka 7,36 kN; tolerance 0,02 (15,35–15,97, which rejects 15, 16 and 20).

## Polish
- inquiry.json:87 (pred-2, right option's feedback) — after the grip fails the friction in the model is perpendicular to the car's velocity, so it no longer points exactly at the track's centre — "Kitka kääntää autoa yhä sisäänpäin mutta ei riitä kääntämään sitä radan tahtiin".

## Checked
- The previous Blocking (19,81 m/s, where 20 was accepted) is gone: wet asphalt, answer 15,66 recomputed; mistakes 22,15 and 245,25 agree with their feedback.
- Definitions and causality: Δv, the limit of a short interval, a_n perpendicular to v, keskeisvoima as a sum of real forces, keskipakoisvoima only in the rotating frame: right and the same in theory, summary and feedback.
- Worked example: 6000 N, μ₀ ≥ 0,5097, stated as 0,51 (rounded up, as a minimum should be).
- Experiment 1: 750, 3000, 6750, 12 000, 18 750, 27 000 N against 11 772 N; experiment 2: ratio 0,920 for every mass; each locks everything but its varied quantity.
- Transfer 15,34 m/s (18,79; 10,85), check 2 148,0 N (47,12; 294,3), check 3 0,765 N and 1,67 N.
- Force diagrams: friction towards the centre, N < G on the crest, N > G in the dip, acceleration apart from the forces; each wrong option has only its intended error.
- Graph a_n(v): 2,0, 8,0 and 4,0 m/s² at the marked places.
- sim.js: F_μ = min(mv²/r, μ₀mg), slide radius v²/(μ₀g); the simplification of the slide is stated in the model box.
