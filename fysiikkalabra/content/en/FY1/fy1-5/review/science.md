VERDICT: PASS
CONTENT-HASH: ed3778122daec121

## Blocking

## Polish
- lesson.md:176 (carried over, outside this diff) — the earlier point on "about 1 AU" (up to about 2 AU peak to peak) stands as before.
- inquiry.json Prediction 1, new opt-curve option — its reason "because the cart is speeding up" contradicts the prompt's "moves steadily", so it can be ruled out from the wording alone without reading the graph shape. Pedagogy's call; the physics is right.

## Checked
- Delta only: one added option in Prediction 1 (text, figure fy1-5/opt-curve, feedback) and the teacher's approval of the figure. The existing options, their feedback and the correct flag are unchanged. Exactly one option is still correct (the line exactly through the origin).
- The new option is really wrong. With $v = 2.0\,\text{m/s}$ from the zero point, the model gives 0, 4.0, 8.0 and 12 m at 0, 2.0, 4.0 and 6.0 s. These lie on a straight line.
- The feedback is right. It says the cart covers the same distance each second, and that doubling the time doubles the position (true because $s_0 = 0$). Its values 4.0 m and 8.0 m match the model. "A curve would describe accelerating motion" is qualitatively correct and within FY1 scope.
- opt-curve (figures.py:288, shot fig-5): the points are (0, 0), (2, 1.6), (4, 6.4) and (6, 14.4) m. They lie exactly on the drawn curve $s = 0.4\,\text{m/s}^2 \cdot t^2$, which gets steeper with time, as the caption says.
- The figure uses the same axes as the other options (t 0–7 s, s 0–18 m) and carries no verdict.
- The hash was ed3778122daec121 (`--lang en`) at the start and at the end.
