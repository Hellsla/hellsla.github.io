VERDICT: FAIL
CONTENT-HASH: a0326e268a2f0f8e

Checked: all 28 tasks in fi, en and fi-easy. I recomputed every numeric answer and every `mistakes[].value` from the task text in one Python script. I ran every mistake through the page's own `flJudge` rule (templates/virhe.js). I fitted the fy3-3 points by least squares (slope 0,276 kPa/°C, p(−100 °C) = 47,5 kPa, the same as the ideal-gas value 75 · 173/273). I checked torque balance about the plank centre and the trapezoid area. I checked every figure claim (fy1-8/setup, fy4-5/virhe, fy6-1/virhe-kaavio, fy1-2/ruler-read, fy3-3/extrapolation-points, fy4-2/fall-points, fy5-2/virhe, fy4-2/ex-tv) against its catalog description. Across the three languages, every number, correct-option position, tolerance and mistake value matches. I read the meaning of the tasks with findings in en and fi-easy. Heat wording follows the guardrail ("siirtyy ympäristöön lämpönä"; no "lämmöksi"). I saw no copy of a known task.

## Blocking
- **p-27 (fi, fi-easy), A, causality.** The correct option's feedback says "laskettu $c$ lähestyy oikeaa arvoa alhaalta". The heat loss makes c too large (p-20, and this task's own stem and solution), so c approaches the true value from above. The en text correctly says "from above". Fix fi and fi-easy.
- **p-19 (all), A, mistake.** The value `36000` is 7200 J / 0,200 kg. That means the student forgot ΔT, not the mass. Forgetting the mass gives 7200 / 8,6 = 837. The feedback "Unohdit jakaa massalla" is therefore wrong for this value.

## Major
- **p-19 (all), significant figures.** ΔT = 8,6 K has two significant figures, so the result is c = 4,2 · 10³ J/(kg·K). CLAUDE.md allows "three … unless the data has fewer", and unit.md l. 357 says the same. The solution gives ≈ 4190 with no reason for its precision. Its reasonableness check matches the 3-figure table value, which the data cannot resolve. The answer field (tolerance 2 %) accepts 4200, so only the solution text needs to change.

## Polish
- p-13: give the agent of $\overline{F}$ in the stem, e.g. "Laatikkoa vedetään narulla". Without it a student may judge that F should not be drawn at all.
- p-22: the solution reads the slope from the first and last raw points and calls them "suoralla". The fitted line gives the same values (75,1 and 102,7 kPa). Say "sovitetulta suoralta luetaan" to keep the guardrail wording.
- p-21: 13 % is exactly at the 4 % edge of the tolerance. It is accepted, but with no margin.
- Like p-19, the tier-2 numeric solutions p-22, p-26 and p-28 give no reason for the number of figures in the answer.
