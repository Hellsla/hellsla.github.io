VERDICT: PASS
CONTENT-HASH: 38b97e38697e232f

## Blocking

None.

## Polish

1. s7 a, hint 2 and solution "Principle"/"Formula": the circumference is named $\ell$, then used as $s = Nl$, $v = \tfrac{Nl}{t}$. Write $N\ell$ throughout, as the diff did elsewhere.
2. s8 c (criteria and solution): the critical angle is $\alpha_\text{c}$; unit.md, s2 and the inquiry use the MAFY symbol $\alpha_\text{r}$. Use $\alpha_\text{r}$.
3. teacher.md, Investigate: "why the slit removes the braking". The data ($0.62\,\text{s}$ against free fall $0.46\,\text{s}$) and the inquiry feedback say the braking stays small, not zero. Write "almost removes".
4. inquiry `aurinkolasit`: the prompt says the forest is dimmed "only a little", the correct feedback says about half of its light passes. Say "dims the forest much less than the glare" or similar, so the two agree.
5. Common mistakes "Small angle in a grating" and inquiry lt-6/prior use $\theta$ for the grating angle, the formula block $\alpha$. The added note fixes the order symbol only; one sentence could say $\theta$ is used in the tasks.

## Checked

- One script (scratchpad `chk.py`) recomputed every number from the task text with my own formulas next to answers.py: s1–s9 answers and intermediate values, every inquiry number, numeric answer and mistake value, the exit ticket and teacher.md (hook bar 0.378 is to scale). All agree.
- Independent checks beyond answers.py: least-squares fit of s3 (k = 2.421 µT·m, b = 10.5 µT, µ0 = 1.268·10⁻⁶) against the read line; finite-wire field at 50 cm (4.3 µT < 4.8 µT, so the "too large" claim holds); rainbow angles for n = 1.331/1.343 (42.4°, 40.6°); s5 uncertainty range 529.6–534.8 nm; LHC rounding interval 2.99762–2.99799·10⁸ m/s contains c; s8 line from the fy7-10/fit source data (intercept −0.004, points 0.443/0.890).
- Figures fy7-7/trace (12 V, 40 ms), fy7-2/track-sign, fy7-5/flux-task-2 and fy7-10/fit match the options and solutions.
- Physics: Lenz directions, eddy-current braking, DC transformer, fibre bending, thin-film inversions, grating vs dispersion, cyclotron, s7 relativity remark. Each choice has exactly one correct option.
- Rubric points: each part's criteria sum to its points; 7 × 15 + 20 + 12 = 137 as in teacher.md. Sig-fig reasons hold.
- Diff since 2cbf331: ℓ notation, the order-symbol note, new prediction `putki-ennuste` (correct option right, before the data), revised hints and assumption in `aineisto`: correct.

## Scores

Definitions 5 · Models and conditions 5 · Causality 5 · Quantitative 5 · Simplifications 5 · Consistency 4 · Assessment 5
