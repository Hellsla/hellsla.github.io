VERDICT: PASS
CONTENT-HASH: a1fd4fb919e5e1bf

## Blocking

## Polish
- content/en/FY1/sovella/solutions.md fy1-s2 a) item 4 (carried over, not part of this delta): "The difference of 0.33 s may be entirely measurement error". With a hand-timing uncertainty of about 0.1–0.2 s, much of the difference more likely comes from the push and the lowered ramp (item 1). Suggest "without an uncertainty estimate one cannot tell whether the difference is larger than the uncertainty".

## Checked
- Delta since the version I passed (9fa139dd20159877), from git diff of the content folder and lessons/FY1/sovella: one sentence in tasks.json (intro), one in solutions.md (fy1-s1 c), and one added fit in answers.py. figures.py is unchanged.
- fy1-s1 c), new sentence with two fits. My own least-squares fit gives:
  - points t ≥ 0.4 s: 0.7998 m/s, which rounds to 0.800 m/s; standard error 0.0010 m/s;
  - points t ≥ 0.6 s: 0.7993 m/s, which rounds to 0.799 m/s; standard error 0.0012 m/s.
  - Both agree with the text and with answers.py. The fits differ by 0.0006 m/s and the standard errors are about 0.001 m/s, so "the third significant figure can be justified, the fourth cannot" holds.
- The two fits now match the b) criterion and the accepted-answers line, which both allow t ≥ 0.4 s or t ≥ 0.6 s.
- Intro, new sentence on reasonableness: it agrees with the reasonableness lines of s1 b) and s2 b). No rubric point depends on it.
- Other numbers recomputed, all agree:
  - s1: 0.80 m/s from the line; constant term −0.16 m; 7.8 m at 10 s with either fit; largest deviation from the line 1.9 mm;
  - s2: means 2.37 s and 2.40 s; half-ranges 0.08 s and 0.07 s; standard errors 0.031 s and 0.025 s; difference 0.03 s; original difference 0.328 s.
- Rubric points add up in every part (12, 15 and 14). Scope stays within FY1; the data is labelled as made up.
- Translation: the delta says the same as the Finnish original. A script compared every number in tasks.json and solutions.md (figure markup excluded) with the Finnish files: no differences. I also read the full text; physics, conditions and rubric criteria match the original.
- The hash was a1fd4fb919e5e1bf at the start and at the end.
