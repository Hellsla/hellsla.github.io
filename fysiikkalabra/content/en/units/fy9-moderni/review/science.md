VERDICT: PASS
CONTENT-HASH: 245c6dff65a38747

Full review, round 2 (en). Round 1 (hash 8dec4665f0e7d57a) passed the unit texts, inquiry.json, teacher.md, the Sovella tasks, the solutions, answers.py and the figures. The only content change since then is one paragraph of the s4 b solution (`git diff HEAD~3`: solutions.md, 1 line). The unit hash was the same at the start and at the end.

## Blocking
None.

## Polish
- [Minor, consistency] Still open from round 1: teacher.md says "All the data are invented examples". That sentence should exempt s7's sourced figures.
- [Minor] Still open from round 1: answers.py s1 uses 1 u = 1.66054e-27 kg, but the task gives 1.66e-27 kg. The answer is inside the tolerance.

## Checked
1. s4 b, new sentence: "The mean life of radon is about 5.5 days, so decay removes only a little of it; most radon leaves with the exchange of air."
   - I recomputed τ = T½/ln 2 = 3.8 d/0.693 = 5.48 d ≈ 5.5 d. With the true value of 3.82 d, τ = 5.51 d.
   - Decay rate: λ = 0.0076 1/h. A typical dwelling exchanges about 0.5 of its air per hour, so air exchange removes about 65 times as much radon as decay does. The new mechanism is correct.
   - It replaces the old statement that, with the windows shut, "as much radon decays as comes in". That statement was wrong: decay is not the main sink.
   - The causal chain is right. With the windows shut, inflow stays the same and outflow by air exchange drops, so the steady-state concentration rises. Ventilation, sealing the cracks and a radon extraction fan are the right remedies.
2. Consistency with the rubric: the s4 b conclusion criterion ("as much new radon comes in as before but less of it leaves, so the concentration increases") now matches the solution. Hints h1–h3 and the common mistakes do not contradict it either.
3. s4 numbers recomputed:
   - 30/3.8 = 7.89 half-lives
   - (1/2)^7.89 = 0.0042, that is 0.4 %
   - 450/300 = 1.5
   - the Ra-226 half-life of about 1600 a is correct
4. s4 a and c are unchanged and still correct: the inhaled alpha-emitting progeny with w_R = 20, and a 60 keV photon cannot activate nuclei (MeV binding energies).
5. Everything else is unchanged from the round-1 full review, whose recomputation, figure checks, points total (136), choice keys, rubrics and scope checks stand. No guardrail breach.
