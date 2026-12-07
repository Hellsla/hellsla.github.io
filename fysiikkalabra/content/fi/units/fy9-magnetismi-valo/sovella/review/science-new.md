VERDICT: FAIL
CONTENT-HASH: 1e5744571b01ea64

## Blocking
1. **A, s12 c and s16 b: the model answer's own rounding fails its check.** $\Delta x = 12\,\text{mm}$ is $3{,}2\,\%$ from $12{,}4$ (tolerance $0{,}03$); $v = 0{,}15\,\text{m/s}$ is $2{,}04\,\%$ from $0{,}147$ (tolerance $0{,}02$). A student who rounds to two significant figures, as the solution does, is marked wrong. Widen the tolerances (0,04 and 0,03).
2. **A, s14 a: significant figures contradict the tolerance.** The solution says the frequency has two significant figures, as $8{,}0\,\text{ms}$ does, but it writes $125\,\text{Hz}$. The correct two-figure answer, $1{,}3\cdot10^2\,\text{Hz}$, is $4\,\%$ off and fails the $2\,\%$ tolerance. Either give $T = 8{,}00\,\text{ms}$ or widen the tolerance to at least 0,04 and state $1{,}3\cdot10^2\,\text{Hz}$.
3. **B, s15: a phone charger is described with an AC output.** The task gives the "antojännitteen tehollinen arvo $5{,}0\,\text{V}$", and the source_note says this matches an ordinary charger. A phone charger gives DC, and modern ones are switch-mode with no 50 Hz transformer of 4600 turns. Part a equates the output voltage with the secondary voltage, so it holds only for an AC device. Use a device whose output really is AC (for example a 12 V halogen-lamp or model-railway transformer), or say that $5{,}0\,\text{V}$ is the secondary voltage before rectification and drop the claim that this is a typical charger. Change en and fi-easy the same way.
4. **A, s15 c criterion 4 (laminated core):** the task does not ask about the core or eddy-current losses, but the rubric awards a point for it. Move it to the model answer as an extra, or add the question.
5. **A, s16 d criterion 4 (testing the prediction):** the task does not ask how to test the prediction, but the rubric awards a point for it. Remove it, or award the point for a justified time estimate between $0{,}45\,\text{s}$ and $6{,}8\,\text{s}$.

## Polish
- s12 a: the conversion criterion also requires the unasked remark that $v$ does not depend on mass or charge. s13 a: the `uncertainty` criterion asks for something the part does not ask.
- s11 c: tasks.json gives $8{,}0\,\mu\text{Wb}$ but solutions.md gives $8{,}1\,\mu\text{Wb}$. s11 d rubric: "putken pyörrevirrat", but there is no tube; the solution correctly says "käämin kehyksessä".
- s11 a: $h = 0{,}400\,\text{m}$ has three significant figures, so $2{,}80\,\text{m/s}$. s14 d: $t = 2{,}0\,\text{ms}$ has two significant figures, so the three-figure reason given for $191\,\text{V}$ is weak.
- s13 c: "eteläpuoli" → "etelänapa".
- s15 c: the rubric says "vastasähkömotorinen voima", the solution "vastajännite". Use one term, the glossary's.

## Checked
I recomputed every answer and intermediate value of s10–s16 in one script (`/tmp/claude-0/s/587224599191/scratchpad/re.py`). Every tasks.json value agrees with my values and with answers.py within its tolerance. That includes the sums (9,49 and 23,54; 20,79 and 22,75), the ratios, $r_{22} = 68{,}4\,\text{mm}$, $\sin 36^\circ$, $P_\text{otto} = 11{,}96\,\text{W}$ and the wrong-mode value $3{,}6\,\text{V}$.

Directions are correct:
- s10: the induced current is clockwise seen from above.
- s13: with the field to the right and the force down, the current flows away from the viewer, and the Newton III reasoning is right.
- s16: the forces push and pull the magnet upward.

The points add up. The physics stays within FY7 plus earlier courses. The data tables are plausible, and the systematic trend in s11 is real (0,424 → 0,386). The slit-tube answer agrees with the unit's own data ($0{,}62\,\text{s}$). The tasks are original, with no YTL imitation. Spot check: the en and fi-easy s10, s13, s15 and s16 keep the same physics and directions and carry the same issues. Unit hash unchanged from start to end.
