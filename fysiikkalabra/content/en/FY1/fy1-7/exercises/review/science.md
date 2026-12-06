VERDICT: PASS
CONTENT-HASH: 9e9f92e3a4032622

## Blocking

## Polish
- exercises.json:200 (fy1-7-L1-10) — the task needs the density of air, but neither the task nor the lesson's density table in answers.py gives it. A level 1 student must recall about 1 kg/m³. — Add "the density of air is about $1.3\,\text{kg/m}^3$", or say it is in the chapter's table if it is.

## Checked
- Recomputed all 23 numeric answers in one script against answers.py and exercises.json. All agree, for example L2-06 920 kg/m³ (intercept 85.0 g), L2-09 5493 kg/m³ (Saturn 619, 10 % below NASA's 687), L2-10 2700, L3-03 71.1 m and L3-05 39.9 cm³. The tolerances fit.
- L1-10: $m = 1.29\cdot60\cdot3 = 232\,\text{kg}$, mantissa 2.3, so $10^{2}$. This is the one correct option. R1 holds. R2: 180…271 kg are all $10^{2}$. answers.py asserts this and runs. The ranges h = 2.5…3.5 m and ρ = 1.2…1.29 kg/m³ are defensible.
- L1-10 distractors: ρ guessed 0.1 gives 18 kg, so $10^{1}$. Height 30 m gives 2.3·10³ kg, so $10^{3}$. Water instead of air gives 1.8·10⁵ kg, so $10^{5}$. Each names its error and its number is right.
- The round 1 polish is fixed: decimal points in the en text, and "about a quarter" of a small car.
- L2-09: the flattening explanation is right. Earth's −0.4 % is mostly its own flattening (about −0.33 %). The counterexamples (Jupiter 4.2 times less dense, Saturn 0.42 of Neptune, Mercury denser than Mars) are right.
- L2-05: through the origin with slope 2.70, three points lie above the line and two below, as the solution says.
- L2-07 and L3-04: the displacement errors are right (12 ± 2 ml gives 7.6…10.7; a −16.7 % error points to copper instead of lead).
- L3-01 b) and L3-02 b) reasoning is right: only the copper object must be hollow; a bubble lowers the mean density.
- The options fit 360 px.
- Hash with --exercises --lang en at the start and the end: 9e9f92e3a4032622.
