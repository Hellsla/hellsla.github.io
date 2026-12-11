VERDICT: PASS
CONTENT-HASH: 96246f49a5eabd40

Checked (round 2): I re-read the changed tasks p-2, p-8 (new), p-13, p-15, p-17, p-19, p-21, p-22 and p-27 in full in fi, en and fi-easy. I spot-checked the rest. I recomputed every numeric answer and every `mistakes[].value` from the task text in one Python script and ran each through the page's `flJudge` rule (templates/virhe.js, step 0, not exact). Every answer comes out "ok" and every mistake "no", so no mistake falls in "Lähellä". I compared tier, kind, answer, unit, tolerance, figure, the correct-option position and the mistake values across the three languages: they all match. I refitted the fy3-3 points by least squares (k = 0,276 kPa/°C, p(−100 °C) = 47,5 kPa) and checked the figure claims against catalog.json.

Round-1 fixes verified:
- p-19: answer 4200, and the solution gives 4,2 · 10³ with the two-figure reason (exact value 4186). 36000 = 7200/0,200 now says "forgot ΔT", and the new 837 = 7200/8,6 says "forgot the mass". Both are correct.
- p-27 (all three languages): c decreases towards the true value, which is consistent with the stem and the solution.
- p-22: the slope is now read from the fitted line.
- p-21: tolerance 5 %, so 13 % is accepted with margin and 6,25 is still rejected.
- p-8 (new, `fy1-3/pendulum-dots`): exactly one option is correct (random error, reduced by repeating and taking the mean). The distractors and their feedback are right. The claims "12,2 s…12,9 s" and "no result deviates clearly" match the description, and the claim about systematic error follows the guardrail.
- p-2 and p-17: these now read the figure, and the description supports them (s is the varied variable and t the measured one; millimetre marks on the ruler).
- p-13 (fi, fi-easy): F is named as the rope's pull.
- p-15: wording only.

## Polish
- p-13 (en): the stem still lacks the agent of $\overline{F}$ ("where $\overline{F}$ is the pull of the rope"), which fi and fi-easy now give. Add it so the three languages say the same.
- p-8 (fi, fi-easy) feedback: "vuoroin toiseen ja vuoroin toiseen suuntaan" should be "vuoroin yhteen, vuoroin toiseen suuntaan".
- The tier-2 numeric solutions p-22, p-26 and p-28 still give no reason for the number of figures in the answer.
