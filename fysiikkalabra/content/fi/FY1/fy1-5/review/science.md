VERDICT: PASS
CONTENT-HASH: 2208bd6a015df8b7

## Blocking

## Polish
- lesson.md:121 (carried over from my last report, not touched by this diff) — "oli ylityksen aikaan $15{,}341\,\text{km/s}$" gives the present-day JPL speed. — Remove "ylityksen aikaan" or date the value.

## Checked
- The diff only adds `layout: figures` and one figure per option of Ennuste 1. The option texts, the feedback and the correct flag are unchanged.
- Each figure id sits on the matching option:
  - opt-offset on "leikkaa s-akselin kohdassa s > 0";
  - opt-origin on the correct "täsmälleen origon kautta";
  - opt-scatter on "lähellä suoraa mutta ei täsmälleen".
- opt-origin (figures.py:278, shot fig-4): the points are (0; 0), (2; 4), (4; 8) and (6; 12) m, exactly on s = 2,0 m/s · t. This matches the prompt's 2,0 m/s and the feedback's 4,0 m at 2,0 s and 8,0 m at 4,0 s.
- opt-offset (fig-3): the points are (0; 4) to (6; 16) on a line of slope 2,0 m/s with s₀ = 4 m, as the caption says. Only the intercept differs from the correct option, so the distractor isolates the misconception the feedback repairs.
- opt-scatter (fig-2): the points are 0,5, 3,4, 8,6 and 11,5 m around the line s = 2t. Two lie above it and two below, as the caption says. The line itself is the correct line, so the figure shows the misconception (noise in model values) and nothing else.
- All three figures use the same axes: t from 0 to 7 s, s from 0 to 18 m, with labelled units.
- No figure carries a verdict, so the prediction is not given away.
- The hash was 2208bd6a015df8b7 at the start and at the end.
