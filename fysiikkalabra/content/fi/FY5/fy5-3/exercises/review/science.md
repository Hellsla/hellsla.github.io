VERDICT: PASS
CONTENT-HASH: 8d69012d9183b87b

## Blocking

## Polish
- content/fi/FY5/fy5-3/exercises/solutions.md:331 — the L1-12 Järkevyys range r = 6357…6378 km uses the polar radius, which does not apply to someone standing on the equator — keep only the range of T (464…465 m/s), or call 6357 km a deliberately rough value (carried over, not part of this diff).

## Checked
- Judged the diff: L1-11 Muunnokset and Sijoitus, and the four approved option figures of L1-06.
- Recomputed: T = 365 · 24 · 3600 s = 31 536 000 s = 3,1536·10⁷ s, and v = 2π · 150·10⁶ km / 3,1536·10⁷ s = 29,886 km/s, so 29,89 km/s. The rounded 3,15·10⁷ s would have given 29,92 km/s, so the correction makes the shown step consistent with its result.
- The answer 29,9 km/s with three figures is unchanged and agrees with answers.py (29,8858).
- The old value 3,15·10⁷ s is not left anywhere in the exercise set.
- Option figures (drawing code): the arrows point towards the centre, away from it, along the tangent (counterclockwise at both points) and in one fixed direction. Only the tangent one is right for circular motion, and each description matches its drawing.
- The hash was the same at the start and the end.
