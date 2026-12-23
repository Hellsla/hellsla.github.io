VERDICT: PASS
CONTENT-HASH: 5864b1b519e32a52

## Blocking

## Polish
- content/fi/FY5/fy5-3/exercises/solutions.md:331 — the L1-12 Järkevyys range r = 6357…6378 km uses the polar radius, which does not apply to someone standing on the equator — keep only the range of T (464…465 m/s), or call 6357 km a deliberately rough value (carried over, not part of this diff).

## Checked
- Judged the diff: the L1-12 Järkevyys sentence in solutions.md and the feedback of the L1-12 option 10² m/s in exercises.json (compared with the previous committed version).
- Järkevyys: "vauhti on tasainen, nopeuden suunta kääntyy hyvin hitaasti" is right (one turn in 24 h, v²/r ≈ 0,034 m/s²) and corrects the earlier "nopeus on tasainen", which contradicted the lesson: the velocity changes in circular motion.
- Recomputed: v = 2π · 6,378·10⁶ m / 86 400 s = 463,8 m/s = 1670 km/h; the range 462…465 m/s holds; r/T = 73,8 m/s, so the "noin 74 m/s" of the forgotten 2π is right.
- Order of magnitude: 4,6 > 3 rounds up to 10³ m/s, by the same rule in the feedback, the correct option and the solution. Exactly one option is correct; the other distractors' values (11 100 m/s and 1,7·10⁶ m/s) are right.
- The hash was the same at the start and the end.
