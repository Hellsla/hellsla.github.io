VERDICT: PASS
CONTENT-HASH: acb398a6f3a364ce

## Blocking

## Polish
- solutions.md fy6-1-L1-10 — the range $9.5…10.5\,\text{mA}$ is only ±5 %; 8…12 mA would also stay at $10^{17}$ and be a stronger check. Optional.

## Checked
- Delta only: fy6-1-L1-10 (choices, solution, answers.py), the "almost simultaneously" wording, L3-05 without "Example data".
- $N = It : e$ recomputed: 6.24·10¹⁶, order of magnitude 10¹⁷; at 9.5 and 10.5 mA 5.93 and 6.55·10¹⁶, the same.
- Wrong choices recomputed: 10 µA gives 6.2·10¹³ (10¹⁴), 1.0 mA gives 6.2·10¹⁵ (10¹⁶), 1.0 A gives 6.2·10¹⁸ (10¹⁹). Every feedback is right; exactly one choice is correct and matches `answer`.
- The solution is symbolic first, with the conversion and a rounding reason; the asserts in answers.py agree.
- The new wording agrees with the finite spreading speed taught in the lesson.
- L3-05 recomputed: 0.0192 mm/s; the numbers are unchanged.
- Hash read at the start and at the end: unchanged.
