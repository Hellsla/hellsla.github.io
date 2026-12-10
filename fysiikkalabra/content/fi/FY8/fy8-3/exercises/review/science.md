VERDICT: PASS
CONTENT-HASH: 878937acb40d400a
SCOPE: delta added-exercise from 4e625853c2c4f21a base 80871a5bf658

## Blocking

## Polish
- exercises/exercises.json:267 (fy8-3-L2-10) — the lesson says Bohr's orbits are not real and that today's atomic model has no orbit. The task frames itself "Bohrin mallissa", so it is fine. One clause in the Järkevyys, such as "nopeus on Bohrin mallin suure; aaltomekaanisessa mallissa elektronilla ei ole rataa", would keep the misconception box and this task consistent. Optional.

## Checked
- Hash 878937acb40d400a at the start and the end. The delta is only `fy8-3-L2-10`.
- Physics: in the Bohr model the ground-state kinetic energy equals the ionisation energy, 13,6 eV, so the data is right. The task gives it, so the task needs no derivation outside the lesson's scope.
- Own recompute: E_k = 2,18·10⁻¹⁸ J and v = √(2E_k/m) = 2,19·10⁶ m/s. The mantissa is 2,2 < 3, so the answer is 10⁶ m/s. The choice marked correct is right.
- Range: 13,5…13,7 eV gives 2,18…2,19·10⁶ m/s. The range, the reference estimate and the head estimate of 2·10⁶ all round to 10⁶.
- Wrong choices: mass in grams gives 6,9·10⁴ (mantissa 6,9, so 10⁵ ✓). No square root gives 4,8·10¹² (10¹³ ✓; that is 1,6·10⁴ c, so "yli 10⁴ kertaa" is right). eV not converted gives 5,5·10¹⁵ (10¹⁶ ✓; 1,8·10⁷ c, so "yli kymmenen miljoonaa" is right).
- Reason feedbacks: 0,7 % of c is right (0,73 %). The claim that no massive particle reaches c is right.
- The use of the classical formula is justified (v ≪ c), as the Periaate and the Järkevyys state.
- The solution is complete, and the rounding is explained by the mantissa rule.
- The answers.py guard runs without an assertion error and matches my values.
