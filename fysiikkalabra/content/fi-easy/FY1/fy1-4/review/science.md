VERDICT: PASS
CONTENT-HASH: 618d3e13ea6ac2b3

## Blocking

## Polish
- lesson.md:172 (pysahdy): carried over from the previous round. "kuormituksen $x$" still has no unit or definition. It does not change the answer.

## Checked
- Delta only: `"layout": "figures"` and the three option figures of Ennuste 1. Hash 618d3e13ea6ac2b3 (`--lang fi-easy`) at the start and at the end.
- All three figures use the prompt's data, `CART` = (1; 0,6) … (6; 2,9) m, on the same axes, so only the line differs between the options.
- opt-poly: the line goes through every point. Its segment slopes are 0,2/0,8/0,5/0,3/0,5 m/s, which match the feedback.
- opt-fit: the line goes through (0; 0) and (7; 3,5), so $k = 0{,}50\,\text{m/s}$. Residuals: +0,1/−0,2/+0,1/+0,1/−0,1/−0,1. That is 3 above, 3 below and none on the line, as the option, the feedback and the caption say. RMS $d = 0{,}122\,\text{m}$, which matches "≈ 0,12".
- opt-first: the line goes through (0; 0) and (5,83; 3,5), so $k = 0{,}600\,\text{m/s}$ and it passes through (1; 0,6). The other five points are below it, as the caption says. RMS $d = 0{,}436\,\text{m}$, which matches "0,44", about 3,7 times the best fit ("noin nelinkertainen" is fine).
- The figures and feedback carry the line through the origin's physical reason: the push came from $s = 0$ at $t = 0$, as stated in the prompt.
- No figure gives away the verdict: the correct option looks the same as the others. Exactly one option is correct.
