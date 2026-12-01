VERDICT: PASS
CONTENT-HASH: 5d24bdb32e2117a4

## Blocking

## Polish
- content/en/FY1/sovella/solutions.md fy1-s2 a) item 4 — "The difference of 0.33 s may be entirely measurement error": with hand timing of about 0.1 s, the difference is more likely due to the push and the lowered ramp (item 1). Suggest "without an uncertainty estimate one cannot tell whether the difference exceeds it".
- content/en/FY1/sovella/solutions.md fy1-s2 a) item 3 — reaction time "0.1–0.2 s" is followed by the fix "give the times to hundredths". This is consistent only because the spread of the repeats (±0.08 s) is then stated. Suggest "and state the uncertainty" in the fix itself.

## Checked
- One script recomputes every number:
  - s1 floor fit: 0.7993 m/s, intercept −0.160 m (t ≥ 0.6 s); 0.7998 / −0.161 for t ≥ 0.4 s.
  - s1 points read off the line (0.6 s; 0.32 m) and (2.0 s; 1.44 m) give 0.80 m/s; the line at 10 s gives 7.83 m.
  - s2 means: 2.37 and 2.40 s.
  - s2 half-ranges: 0.08 and 0.07 s; difference 0.03 s; standard errors 0.031 and 0.025 s.
  - All agree with answers.py.
- s1 data matches uniform acceleration on the ramp: a = 2.0 m/s², s(0.2 s) = 40 mm, and the speed at the 16-cm end is 0.80 m/s. This gives the intercept −0.16 m and the mechanism in d).
- s1 floor residuals are at most 1.9 mm, below the 2.5-mm pixel. The 3-mm uncertainty and 2–3 significant figures are justified. Extrapolating 8 s is five times the 1.6-s interval.
- s2: equal-size solid spheres roll in equal times whatever their mass, so the data and conclusion are physically right. A ramp acceleration of 0.43 m/s² is plausible.
- Guardrails: half-range is used as a cautious estimate, not as the uncertainty of the mean. Overlap means "cannot be shown". The conclusion is limited to the conditions studied.
- Rubric:
  - criteria ask only what the task gives;
  - points add up: s1 12, s2 15, s3 14;
  - alternative methods are accepted.
- Scope: within FY1 (s = s0 + vt, uncertainty, experiment design).
- Data is marked as example with a source note.
- Content and numbers are identical to the Finnish version.
- The hash was 5d24bdb32e2117a4 at the start and at the end.
