VERDICT: PASS
CONTENT-HASH: 28b76f1ed52644b6

## Blocking

## Polish
- lesson.md:121, "oli silloin v = 15,341 km/s" (carried over, outside this diff): the JPL value is a present-day value. Give it its date or drop "silloin".
- lesson.md:55, "nopeus on sama kuin keskivauhti" (carried over): this holds only for $v > 0$. The chapter keeps to the positive direction.
- inquiry.json ennuste-1, new opt-curve option: its second sentence "Kärry kiihtyy." contradicts the prompt's "liikkuu tasaisesti". A student can rule the option out from the wording alone, without reading the graph shape. This is pedagogy's call; the physics is right.

## Checked
- Delta only: one option was added to Ennuste 1 (its text, figure fy1-5/opt-curve and feedback), and the teacher approved the figure.
  - The existing options, their feedback and the correct flag are unchanged.
  - Exactly one option is still correct: the line exactly through the origin.
- The new option is really wrong. With $v = 2{,}0\,\text{m/s}$ from the zero point, the model gives $0$, $4{,}0$, $8{,}0$ and $12\,\text{m}$. These lie on a straight line.
- The feedback is right on four points:
  - the cart covers the same distance every second;
  - doubling the time doubles the position, which holds because $s_0 = 0$;
  - the values $4{,}0\,\text{m}$ and $8{,}0\,\text{m}$ match the model;
  - "Käyrä kuvaisi kiihtyvää liikettä" is correct qualitatively and stays within FY1 scope.
- opt-curve (figures.py:288, shot fig-5):
  - The points (0; 0), (2; 1,6), (4; 6,4) and (6; 14,4) m lie exactly on the drawn curve $s = 0{,}4\,\text{m/s}^2 \cdot t^2$. The curve steepens, as the caption says.
  - It uses the same axes as the other options (0–7 s, 0–18 m) and gives no verdict.
- The hash was 28b76f1ed52644b6 (`--lang fi-easy`) at the start and at the end.
