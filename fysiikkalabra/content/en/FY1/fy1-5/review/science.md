VERDICT: PASS
CONTENT-HASH: 1f40acff9bc7c46c

## Blocking

## Polish
- lesson.md:176 — the earlier polish point on "about 1 AU" (up to about 2 AU peak to peak) is outside this diff and stands as before.

## Checked
- Delta only: inquiry.json Prediction 1 gained `layout: figures` and one figure per option (opt-offset, opt-origin, opt-scatter); the option texts, feedback and correct flag are unchanged.
- opt-origin (the correct option): the points (0, 0), (2, 4), (4, 8), (6, 12) m lie exactly on s = (2.0 m/s)·t. These are the prompt's model values at 0, 2.0, 4.0 and 6.0 s, and they match the feedback (4.0 m at 2.0 s, 8.0 m at 4.0 s).
- opt-offset: the points lie exactly on a line with the same slope of 2.0 m/s and an intercept of 4 m, (0, 4) to (7, 18). Only the initial position differs, which is the misconception the option and its feedback name.
- opt-scatter: the points (0, 0.5), (2, 3.4), (4, 8.6), (6, 11.5) m deviate by 0.5–0.6 m on both sides of s = 2.0t. This fits "close to the line but not exactly on it".
- All three use the same axes (t 0–7 s, s 0–18 m), and only the points and the line differ. No figure reveals the verdict.
- Hash 1f40acff9bc7c46c (--lang en) at start and end.
