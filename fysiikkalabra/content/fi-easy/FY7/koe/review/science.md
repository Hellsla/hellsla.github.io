VERDICT: PASS
CONTENT-HASH: 18840f3bc3f94960

## Blocking
None.

## Polish
- k2 d, Periaate: "kun nopeus on kohtisuorassa kenttään" attaches the condition to the wrong claim (carried over). The magnetic force is always perpendicular to both; v ⊥ B is what makes the path a circle.
- k7 c, Hyväksytään myös: could accept uncertainties combined in quadrature (2.6 %); same conclusion.
- k2 a: the task says Δ(r²) ≈ 2rΔr, the model answer writes "=". Use ≈ in both.
- k1 d: "magneettivuon Φ muutos ajan funktiona näkyy kuvassa" can be read as a graph of ΔΦ; "Kuvassa on magneettivuo Φ ajan funktiona" is exact (carried over).
- k3 d: "vastus [saisi] lämpöä" could be "vastuksen sisäenergia kasvaisi" (carried over).

## Checked
- Own script from the task data agrees with answers.py, tasks.json and solutions.md:
  - k1: d 0.08 V; i 73.7°.
  - k2: 1.739e11 C/kg; extreme slopes 1.690e-5 and 1.859e-5 m²/V, so ±0.084e11 C/kg.
  - k3: 0.30 V, 0.50 A, 0.060 N, 0.15 W = I²R.
  - k4: 40 Hz, 12.37 V, 0.0516 T, 2788 turns, 3.72 A.
  - k5: 3.327, 3.347, 3.321 µm; ±27, 12, 6 nm; k = 6.
  - k6: 1.728 MW (14.4 %), 57.1 kW (0.48 %); 500 turns; 334 175 €/a; 8.98 a (9.67 a with transformer losses).
  - k7: b = 2.758e-3 m K, 4.8 % low; T against 1/λ gives slope b; 9.47 µm; 5269 K.
- k7 c, new sum: 0.0346 at 2200 K and 0.0330 at 3000 K, so "3–3.5 %" and "3.5 %" are right. 4.8 % is still larger and all five products λT are low, so "probably systematic" stands. Solution and rubric agree.
- k2 a, new hint Δ(r²) ≈ 2rΔr: right for Δr much smaller than r; matches rubric, solution and drawn bars.
- Terms: magneettivuon tiheys, hilavakio and kuori are used throughout; no old form is left. The added explanation of hilavakio (distance between two adjacent slits) is right.
- Against the Finnish exam: same points, correct options, answers, tolerances and criteria.
- Rubric points sum to each part; criteria ask only what the task gives.
- Osa 1: exactly one correct option per item, distractors wrong, explanations right.
- Lenz direction, energy argument, emissivity shift, thin film and scope are in order.
- Figures checked from source, not on a rendered page.
- practice.py check: OK. Hash 18840f3bc3f94960 at start and end.
