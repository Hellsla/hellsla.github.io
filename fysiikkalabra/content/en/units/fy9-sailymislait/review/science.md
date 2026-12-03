VERDICT: PASS
CONTENT-HASH: f7a65804662d9ee2

Full review, round 1 (en): unit.md, inquiry.json, teacher.md and the Sovella set (tasks.json, solutions.md, answers.py, figures.py). The only content change since the last PASS is the s7 c question, which now also asks for the percentage.

## Blocking
None.

## Polish
- teacher.md, fast-student extra: "reaction distance about 19 m" uses the s3 reaction time of 0.86 s, which the text does not name (the lesson's example uses 1.0 s, giving 22 m).

## Checked
- One script recomputed every number from the task data, and all match. Lesson: hero (51 200 kg·m/s; 41 → 20 kJ; arrows and bars to scale), lt-1 to lt-6, air-track losses (1.7 %, 25 %, 41.7 %; mistakes 58.34, 1.39, 65.0), the ball bounce (−1.8), wet road (53 m, 84 m), pyoraily, pienvesivoimala, turvavyo and taklaus (answers and every mistake value), and the checks (53.56 %; 46.44, 7.11).
- Sovella: s1 (26.58 m/s, −19.73 kJ, 48.13 N, 768.8 N), s2 (μ 0.01015, 0.57 m/s, 85 % kept, 1.63 m), s3 (least-squares fit 0.864 s and 6.26 m/s²; the line passes through the points read; 0.637; 85.6 m), s4 (3.375; 9.54 and 12.7 MW), s5 (−11.9/−6.3/−3.7/−2.9 %; one deceleration of about 0.01 m/s² fits all four, so "systematic" is right; 48 %), s6 (3.431, 2.611 m/s, 4926 J, 916 kN, 7.14 K), s7 (2.04 m, −15 J, 2.5 N, 5.0 and 6.32 m/s, 21 %, μ ≈ 0.14, the mass cancels), s8 (5.4 N·s, 12.56 m/s, 33.9 J, 8.04 m, −6.49 J, 1.0 N). answers.py agrees.
- Figures match their sources: palkit-asteikko (40 J, 25 J), tarkistus-kolmio (900 N, 12 ms, 27 squares of 0.2 N·s), pysaytys (80 N/0.04 s, 20 N/0.16 s, equal impulses).
- Physics: conservation conditions are stated where they are used. Friction work is negative. Energy becomes internal energy, never "heat". The wind cube law states its condition (efficiency constant, turbine below rated power), and a = μg is the locking limit on a horizontal road. Each choice question has exactly one correct option, and its feedback is right.
- Rubric criteria sum to each part's points (124 in total, as teacher.md says) and ask only what the task gives. The alternative methods are correct, and all data are labelled as invented. Scope stays within FY1–FY4.
