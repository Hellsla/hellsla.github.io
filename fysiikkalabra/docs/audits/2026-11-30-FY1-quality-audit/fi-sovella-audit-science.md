VERDICT: PASS
CONTENT-HASH: c1ca060ba10bd4ef

Quality audit (science, full), Sovella itsenäisesti FY1, 2026-11-30. Counts: Critical 0, Major 0, Minor 3.

## Blocking
(none)

## Polish
- **Minor (rubric / accepted methods)** fy1-s1 b): the criterion `graph_read` gives its point only for a slope "luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä". The solution itself quotes the least-squares fit, 0,799 m/s, but no `### Hyväksytään myös` covers a student who fits with software or includes the 0,4 s point (both give 0,799–0,800 m/s). Fix: add under fy1-s1 "Hyväksytään myös: kulmakerroin ohjelmiston sovituksesta (pisteet $t \geq 0{,}4\,\text{s}$ tai $t \geq 0{,}6\,\text{s}$), kun sovitus näkyy kuvaajassa."
- **Minor (answer field vs question)** fy1-s2 b): `"answer": {"value": 0.03, "unit": "s"}` is the difference of the means. The part asks for two means, an uncertainty and a yes/no conclusion, and never asks for the difference as such. FY1 is not in `LONG_CHECK_UNITS`, so no student is marked wrong today. Fix: add "Laske keskiarvojen ero" to the part text, or record the means as the answer.
- **Minor (guardrail wording)** solutions.md fy1-s2 a) item 3: "ihmisen reaktioaika vaihtelee noin $0{,}1\text{–}0{,}2\,\text{s}$". The reaction time is about 0,2 s; its variation from trial to trial is smaller, and that variation is what limits a hand-timed span. Fix (guardrails, "Reading a scale"): "käsin otetun ajan epävarmuus on noin $0{,}1\text{–}0{,}2\,\text{s}$, vaikka sovellus näyttää tuhannesosat".

## Checked
- One script recomputed every number:
  - fy1-s1 fit: slope 0,79925 m/s and intercept −0,1600 m for $t \geq 0{,}6\,\text{s}$; 0,79983 and −0,1609 for $t \geq 0{,}4\,\text{s}$.
  - Two-point reading 1,12/1,4 = 0,80 m/s; extrapolation 7,83 m. Residuals at most 1,9 mm, so "enintään noin 2 mm, alle kuvapisteen" is true.
  - fy1-s2: means 2,37 and 2,40 s; half-ranges 0,08 and 0,07 s; difference 0,03 s; standard errors 0,031 and 0,026 s ("noin 0,03 s" is true).
- fy1-s1's example data are physically coherent:
  - The ramp points fit $s = \tfrac12 a t^2$ with $a \approx 1{,}97\,\text{m/s}^2$, giving 39,5 mm at 0,2 s (data 38,9) and speed 0,79 m/s at the ramp foot, the same as the floor speed.
  - That makes the "rampin pisteet suoran yläpuolella" claim, the negative intercept explanation and the "slope too small if ramp points included" mistake right.
- fy1-s2's example data are plausible:
  - A 110 g steel ball and a same-size 16 g ball give 1,14 g/cm³, a real plastic.
  - A 2,4 s roll down 1,2 m implies about a 7 cm rise.
  - Equal times for same-size solid spheres is the correct physics, and the solution never claims a mechanism beyond FY1 scope.
- Uncertainty is treated by the guardrails: half the range is called a simple, cautious estimate, not the mean's uncertainty; overlapping intervals mean the difference "ei voida osoittaa", not "equal"; the conclusion stays within the studied conditions.
- Extrapolation (d): the 8 s beyond a 1,6 s range (5×) is quantified, with a physical reason why the model fails.
- Points add up: s1 3+3+3+3; s2 8+4+3; s3 14 (2+2+2+1+1+2+2+2). Every criterion asks only what its part gives and asks.
- Scope: s = s0 + vt, means, uncertainty and fair test only. No forces or energy are required ("vierimisvastus" is one optional example).
- Both data sets are labelled as examples (`source: example` with a note); nothing invented is presented as measured.

## Scores
- Dimension 1 (physics and maths correctness): **5**. Every number recomputes, the example data are physically self-consistent, and the conditions and model limits are stated; the findings are rubric and wording details.
- Dimension 6 (experimental reasoning, science side): **5**. Selecting the valid data range, pixel-based position uncertainty, fair-test flaws, repeated measurements with uncertainty comparison and extrapolation limits are all asked and modelled correctly.
