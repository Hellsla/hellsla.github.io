VERDICT: PASS
CONTENT-HASH: c8a58a63173a07d5

Round 4 delta review: bc14b869a2..HEAD, limited to the s9 a voltmeter criterion, the drawings list, the reliability table, the science polish of s9 d, `virhe-ja-muutos` and s10 c. The unit hash was the same at the start and at the end.

## Blocking
None.

## Polish
None.

## Checked
- **Round 3 blocking item (s9 a rubric) is fixed.** The 2-point criterion is now two 1-point criteria. One asks for the closed series loop (battery, variable resistor, ammeter). The other asks for the voltmeter in parallel with the variable resistor, not in series, and the ammeter on the battery side of the voltmeter's junction. This matches the model answer and the figure, where the voltmeter's leads join to the right of the ammeter. A diagram with the voltmeter in series now loses a point. Part a still totals 3 and s9 totals 4+4+4+3. fi has the same change.
- **s9 d model answer:** "reduces the voltmeter reading by $R_\text{A}I$ every time, which is the same at the same current" is correct. The voltmeter reads $U = E - (r + R_\text{A})I$, so the error grows with $I$ but repeats exactly, which makes it systematic. This fixes the round 3 polish item. fi says the same.
- **`virhe-ja-muutos` ammeter distractor:** the feedback now states its condition: "if the voltmeter also measures across the ammeter". Under that condition $U = (R + R_\text{A})I$, which changes the slope but keeps the line through the origin, so the distractor stays wrong for the stated reason. The single correct option is unchanged. fi is the same.
- **s10 c prompt** now asks by what percentage $\sin\alpha_1$ changes when the angle changes by $0.5^\circ$. This matches the solution's $\varepsilon = \Delta\alpha/\tan\alpha$. My recomputation gives 2.40 % / 0.318 % (2.39 % / 0.314 % from the extreme values), matching the solution's 2.4 % / 0.32 %, a ratio of 7.5. The hints and rubric are unchanged and still fit.
- **Reliability table (worked example):** I checked only the layout change, which merges kind into the first column. The kinds, directions and sizes are unchanged: 15.8 kJ, 2.2 kJ, 12 %, 1.1 % and 0.2 s / 300 s = 0.07 %. These were recomputed in round 3.
- **Drawings list:** the table became a list. The content is word for word the same, apart from typographic quotation marks. The requirements (ammeter in series and voltmeter in parallel, angles from the normal, absorption up and emission down, no "force of motion") are correct physics and within FY1–FY8 scope.
- No other physics content changed in en or fi within the diff.
