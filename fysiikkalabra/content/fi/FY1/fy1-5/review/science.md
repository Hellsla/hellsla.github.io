VERDICT: PASS
CONTENT-HASH: 832da0c99239477e

## Blocking

## Polish
- lesson.md:121 (carried over, not touched by this diff) — "oli ylityksen aikaan $15{,}341\,\text{km/s}$" gives the present-day JPL speed. — Remove "ylityksen aikaan" or date the value.
- inquiry.json ennuste-1, new opt-curve option — its reason "koska kärry kiihtyy" contradicts the prompt's "liikkuu tasaisesti", so a student can rule it out from the wording alone without reading the graph shape; a reason that sounds plausible (e.g. "koska paikka kasvaa koko ajan") would test the shape better. Pedagogy's call; the physics is right.

## Checked
- Delta only: one added option in Ennuste 1 (text, figure fy1-5/opt-curve, feedback). The existing options, their feedback and the correct flag are unchanged. Exactly one option is still correct ("täsmälleen suoralla, joka kulkee origon kautta").
- The new option is really wrong: with $v = 2{,}0\,\text{m/s}$ and the start at the zero point, the model gives $s = 0;\ 4{,}0;\ 8{,}0;\ 12\,\text{m}$ at $0$, $2{,}0$, $4{,}0$ and $6{,}0\,\text{s}$. These are on a straight line, not on a curve.
- The feedback is right. It says the cart covers the same distance every second, and that doubling the time doubles the position (true here because $s_0 = 0$). The values $4{,}0\,\text{m}$ and $8{,}0\,\text{m}$ match the model. "Käyrä kuvaisi kiihtyvää liikettä" is a correct qualitative statement and stays within FY1 scope.
- opt-curve (figures.py:288, shot fig-5): the points are (0; 0), (2; 1,6), (4; 6,4) and (6; 14,4) m. They lie exactly on the drawn curve $s = 0{,}4\,\text{m/s}^2 \cdot t^2$, which steepens as the caption says.
- The figure uses the same axes as the other three options (t from 0 to 7 s, s from 0 to 18 m, units labelled). The curve leaves the top of the plot just after 6,7 s, after the last point. It carries no verdict.
- The hash was 832da0c99239477e at the start and at the end.
