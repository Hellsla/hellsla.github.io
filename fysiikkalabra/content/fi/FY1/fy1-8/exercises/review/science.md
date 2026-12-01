VERDICT: PASS
CONTENT-HASH: 09de08280b31d094

## Blocking

## Polish
- lessons/FY1/fy1-8/figures.py:271 (fy1-8/two-balls-ramp) — The task now says that, in the picture, the balls also differ in size. The figure's description names the material (a plastic ball and a steel ball) but not the size, so a reader who cannot see the picture misses one of the differences. Also, the figure draws the 200 g steel ball as the larger one (r 18 vs 14 px). A solid 200 g steel ball has a radius of about 1,8 cm, and a solid 50 g plastic ball about 2,3 cm, so the steel ball would be the smaller one. — Fix: add a size word to the description (for example "pienempi/suurempi"), or leave the drawing as it is: a hollow plastic ball is possible, and the task only says the balls differ.

## Checked
- The diff has three changes: the L2-05 task text, the L2-05 Vastaus, and one word in L3-03 ("mittauskerta" instead of "mittaustoisto").
- L2-05 no longer claims "muuttaa vain massaa". The task and the figure now agree that the material and the size are not controlled, and the new question (name one uncontrolled variable) is answered in the Vastaus (size, material). The fairness argument is correct: a real difference could not be attributed to mass alone.
- I recomputed L2-05 in my own script: means 3,12 s and 3,08 s, half-ranges 0,04 s, difference 0,04 s, 100 %; the intervals overlap. The answers.py value and the Järkevyys ("cannot be shown, not proof of no effect") are unchanged and right, as the guardrail requires.
- L3-03: $(60-12)/(6\cdot 2{,}0) = 4{,}0$, unchanged. "Mittauskerta" (one run) is clearer than "toisto" for the 2,0 min unit, and the solution's $t_\text{toisto}$ is still consistent with it.
- No other text in the exercise set still says that only the mass changes. L3-04, which builds on the same data, makes no fairness claim that contradicts this.
- The hash was 09de08280b31d094 at the start and at the end.
