VERDICT: PASS
CONTENT-HASH: 87a966eb725edd2e

## Blocking

## Polish

## Checked
- Delta only: inquiry.json Prediction 1 gained `layout: figures` and one figure per option (opt-poly, opt-fit, opt-first); option texts, feedback and the correct flag are unchanged.
- Each figure matches its own option: opt-poly is the broken line through CART (the six data points of the prompt), opt-fit the line from (0, 0) to (7 s, 3.5 m), slope 0.50 m/s, opt-first the line from (0, 0) to (5.83 s, 3.5 m), slope 0.600 m/s, through (1 s, 0.6 m).
- The figures use exactly the prompt's data (0.6, 0.8, 1.6, 2.1, 2.4, 2.9 m at 1…6 s).
- opt-fit: no point lies on s = 0.5t (residuals −0.1, +0.2, −0.1, −0.1, +0.1, +0.1 m), and there are points on both sides, as the option and its caption say.
- opt-first: every other point is below s = 0.6t (by 0.4, 0.2, 0.3, 0.6 and 0.7 m), as the caption says.
- Feedback numbers recomputed: broken-line slopes 0.2, 0.8, 0.5, 0.3, 0.5 m/s; root-mean-square deviation 0.12 m at 0.5 m/s and 0.44 m at 0.60 m/s; the best slope is about 0.48 m/s.
- No figure reveals the verdict: the axes, points and scale are the same in all three, and only the line differs.
- Hash 87a966eb725edd2e (--lang en) at start and end.
