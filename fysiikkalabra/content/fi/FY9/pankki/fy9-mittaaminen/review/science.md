VERDICT: FAIL
CONTENT-HASH: 99ff6ef5d7badab9

Checked: all 28 tasks in fi, en and fi-easy. I recomputed every numeric answer and every `mistakes[].value` from the task text in one Python script. I ran every mistake through the page's own `flJudge` rule (templates/virhe.js: accepted within max(2 %, tol), "Lähellä" up to 5 %). I fitted the scatter-points and pick-centre data, both least squares and through the origin, using the points in catalog.json and lessons/FY1/fy1-4/figures.py. I checked every figure claim against its catalog description. Across the three languages, every number, correct-option position, tolerance and mistake value matches. I read the meaning of the tasks with findings in en and fi-easy. The conventions follow unit.md l. 357 and physics-guardrails "Measurement and data". I saw no copy of a known task.

## Blocking
- **p-12 (fi, en, fi-easy), A, figure.** The stem says the line in `fy1-4/pick-centre` "ei kulje yhdenkään mittauspisteen kautta". The catalog description does not say this, and the claim is false. The line is the least-squares line through FITPTS, and the point (2; 1,0) lies 0,023 m from it, about 2 px on a 0–4 m axis. The line visibly passes through that point. Remove the claim, or use a figure whose description supports it.
- **p-21 (all), A, mistake.** For the mistake value `79`, the feedback says the student "divided by the volume reading without finding the rise". That error gives 79 g / 50 ml = 1,58 g/cm³ = 1580 kg/m³, not 79. Use 1580 (or 1975 for 40 ml), or rewrite the feedback to describe the error that really gives 79.

## Major
- **p-22 (all), mistake.** The mistake value `193` is 19,3 · 10 in grams, but the answer is asked in kg. The error the feedback names ("used 10 cm³") gives 0,193 kg. Use 0.193.
- **p-23 (all), solution.** It shows $0{,}48 \cdot 9 \approx 4{,}4$, but $0{,}48 \cdot 9 = 4{,}32$. The first slope (0,46) is read from two raw data points. The guardrail says to read it from two points of the fitted line. My fits give 0,480 m/s with an intercept of 0,053 m (s(9) = 4,37 m) and 0,492 m/s through the origin (4,43 m). The option 4,4 m is right. The solution should read the fitted line and show arithmetic that gives 4,4.
- **p-17 (all), tolerance.** The typical mistake 48,7 g is 2,5 % from 47,5. The page therefore marks it "Lähellä" and never shows the mistake feedback, which would tell the student to subtract the zero reading. Lower the tolerance and mark the task exact-like, or change the data so the zero error exceeds 5 %.

## Polish
- The tier-2 numeric solutions p-21, p-22, p-24 and p-25 do not give a reason for the number of figures in the answer (rule 7 (6)). p-19 does.
- p-23: the stem states without a reason that the line passes through the origin. A guardrail asks for a physical reason, for example timing started from rest at t = 0.
