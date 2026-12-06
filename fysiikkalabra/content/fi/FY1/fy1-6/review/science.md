VERDICT: PASS
CONTENT-HASH: 3a35a46cc96a3321

## Blocking

## Polish
- inquiry.json check-1 (carried over, not touched by this diff) — the distractor "Laskeva suora" would be right if upward were positive. The prompt does not say that v is measured downward. — Consider adding "kun nopeus mitataan alaspäin" (C at FY1 level).

## Checked
- The diff only adds `layout: figures` and one figure for each option of check-1. The option texts, the feedback and the correct flag are unchanged, so exactly one option is still correct.
- Each figure id is on its matching option: opt-rising on the correct option, then opt-flat, opt-curve and opt-falling.
- opt-rising (figures.py:257, shot fig-14) is drawn to scale: a line from the origin to (4,25 s; 41,7 m/s), so its slope is G = 9,81 m/s². This matches "kulmakerroin on $g$" and the lesson's vt figure.
- opt-flat is a horizontal line at v = 20 m/s. That is the "nopeus ei muutu" picture the feedback describes.
- opt-curve is v = 2,4t². It starts at the origin and steepens (slope 0 → 20 m/s² at 4,25 s), which is the misconception the feedback names (growing increase per second).
- opt-falling falls from 40 m/s to 4 m/s. Its feedback ("kuvaaja ei ole kappaleen rata", the speed's magnitude grows) still answers what the figure shows.
- All four figures share the same axes and units: t from 0 to 4,4 s, v from 0 to 44 m/s. Only the line differs between them, and none of them carries a verdict.
- The hash was 3a35a46cc96a3321 at the start and at the end.
