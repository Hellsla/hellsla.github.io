VERDICT: PASS
CONTENT-HASH: 792cce79689fef67

## Blocking

## Polish
- content/fi/FY1/sovella/solutions.md fy1-s2 a) point 4 — "Ero 0,33 s voi olla kokonaan mittausvirhettä": with hand timing (about 0,1 s), most of the difference more likely comes from the push and the lowered ramp, which point 1 already covers. Suggested wording: "ilman epävarmuusarviota ei tiedetä, onko ero mittausepävarmuutta suurempi".
- content/fi/FY1/sovella/solutions.md fy1-s2 a) point 3 — the text says reaction time varies by "0,1–0,2 s" and the fix is to report hundredths. This is consistent only because the scatter of the repeats (±0,08 s) is then stated. Suggested change: say "ja ilmoitetaan epävarmuus" in the fix itself.

## Checked
- One script recomputed every number of the solutions:
  - s1, least squares on the floor points: k = 0,7993 m/s and intercept −0,160 m for t ≥ 0,6 s (0,7998 and −0,161 for t ≥ 0,4 s).
  - s1, the two points read off the line (0,6 s; 0,32 m) and (2,0 s; 1,44 m) give 0,80 m/s, and the line at 10 s gives 7,83 m.
  - s2: means 2,37 and 2,40 s, half-ranges 0,08 and 0,07 s, difference 0,03 s, standard errors of the means 0,031 and 0,025 s ("noin 0,03 s").
  - answers.py gives the same values.
- s1 data is consistent with uniform acceleration on the ramp: a = 2,0 m/s², s(0,2 s) = 40 mm, and the speed at the 16-cm ramp end is 0,80 m/s. The negative intercept −0,16 m follows, and the explanation in d) is the right mechanism.
- s1, residuals of the floor points: at most 1,9 mm, which matches "enintään noin 2 mm, alle kuvapisteen". The 2,5-mm pixel supports the uncertainty of about 3 mm, and reporting 0,80 m/s (2–3 significant figures) is justified.
- s1 d): the extrapolation of 8 s is five times the 1,6-s fitting interval. The causes given (rolling resistance, the floor or room ending) are right.
- s2: solid spheres of equal size give equal rolling times regardless of mass, so the data and the conclusion are physically right. The ramp acceleration of 0,43 m/s² (about 3,5°) is plausible for a stack of books.
- s2 b and c follow the guardrails:
  - the half-range is used as a cautious estimate, never called the uncertainty of the mean;
  - overlapping intervals mean the difference "cannot be shown", not that the times are equal;
  - the conclusion is limited to the conditions tested.
- Rubrics:
  - every criterion asks only what the task gives;
  - the points add up (s1 3+3+3+3, s2 8+4+3, s3 14);
  - "Hyväksytään myös" covers a software fit, other uncertainty estimates and other valid flaws.
- Scope: s = s0 + vt, measurement uncertainty and experiment design. No forces or energy are calculated.
- Data honesty: both tasks are marked `example` with a source note; nothing is presented as a real measurement.
- The hash was 792cce79689fef67 at the start and at the end.
