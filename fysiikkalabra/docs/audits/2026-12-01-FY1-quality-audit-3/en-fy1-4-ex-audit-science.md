VERDICT: PASS
CONTENT-HASH: 473bd73c289cfb43

## Blocking

## Polish
- content/en/FY1/fy1-4/exercises/solutions.md:227 — Minor (C/B): L3-04 says as fact that "the spring is overloaded, that is, stretched beyond its elastic range … may be left permanently stretched". The data show only that proportionality ends. Permanent set is not measured, and the proportionality limit is not the elastic limit. Fix: "probably stretched beyond the range where the extension is proportional to the load; removing the load would show whether it stays stretched".
- content/en/FY1/fy1-4/exercises/solutions.md:117 — Minor (significant figures): L3-02 says "two significant figures, because the temperatures were measured to two figures". The last difference, 9 °C, has one figure. Fix: "2,0 to two figures as in the first difference, 18 °C; the last one, 9 °C, limits the precision".
- content/en/FY1/fy1-4/exercises/solutions.md:283 — Minor (consistency with the lesson's "the data points are not joined"): L2-09 a) allows "a thin curve drawn through them". Fix: "a smooth curve between the points may show the daily variation".
- content/en/FY1/fy1-4/exercises/exercises.json:343 — Minor: L2-09 asks for observations "at one-hour intervals", but the fallback table and the solution use two-hour steps. Fix: "at one- or two-hour intervals".
- content/en/FY1/fy1-4/exercises/solutions.md:199 / :132 — Minor: L2-07 states the model as m = kV but reads intercepts of 0,3 g and 0,5 g (fix: "the line passes approximately through the origin"). L3-03 says "an error of 20 %" where it means the worst-case relative uncertainty of k (fix: "relative uncertainty").

## Checked
- I recomputed all 20 numeric answers in one isolated script with my own formulas. All match exercises.json within tolerance, and answers.py computes the same physics.
- Least-squares checks: L2-02 s(8,0 s) = 3,89 m. L2-05 0,0797 mm/g (b 0,19 mm). L2-06 b = 0,829 m (v 0,448 m/s). L2-07 2,707 and 7,835 g/cm³, ratio 2,89. L3-04 (first five points) 0,0802 mm/g, residuals ≤ 0,24 mm, then +3,5 and +12,6 mm.
- L3-05: the student's 0,15/0,475 = 32 %; the correct value is 0,075/0,475 = 15,8 % → 16 %. The least-squares slope of 0,51 m/s lies inside 0,40…0,55. "Not guaranteed" is stated, as the guardrail requires.
- L3-03: the worst-case ΔΔy = 0,2 gives relative errors 0,20 and 0,0125, a ratio of 16.
- L2-09: 1,517 °C/h. The model values 10,2, 13,3, 22,4 and −1,9 °C are right, and the two-hour steps are 3,2, 3,1 and 2,8 °C. The table is labelled as invented.
- L1-09: the MAFY aluminium value 2,70 g/cm³ gives 121,5 g. The 4 % tolerance accepts 1,2·10² g.
- L1-06, L1-07 and L2-08 each have exactly one correct option, and every distractor's feedback is right.
- Rounding reasons cite the limiting datum. Counts (250 sheets) and set times are treated as exact. The sign is justified in L1-04 and L3-01.
- Extrapolations are flagged with their assumption (L2-02, L3-01, L3-04, L2-09 d).
- The scatter-points figure holds the same six points as L2-02, with axes to 9 s for extrapolation. Scope is FY1 throughout.

## Scores
- 1 Physics and mathematical correctness: 4/5. Every answer recomputes. The findings are imprecisions in wording, terms and significant figures, with no wrong result.
- 4 Exercise quality (physics): 5/5. Levels 9/9/5. The set mixes data, graph, error-spotting, uncertainty and validity-range tasks, each with a complete solution.
- 6 Experimental reasoning (physics): 4/5. Fitting, the validity range and the steepest/shallowest-line uncertainty are taught well. L3-04's causal claim goes beyond the data.
