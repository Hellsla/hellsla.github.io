VERDICT: PASS
CONTENT-HASH: ed0805111d2738ec

## Blocking

## Polish
- lesson.md:241 (pysahdy): "kuormituksen $x$" still leaves the quantity on the horizontal axis vague. This is carried over from my last report; the diff did not touch it.

## Checked
- The diff adds only `layout: figures` and one figure per option of Ennuste 1. Option texts, feedback and the correct flag are unchanged.
- Each figure id is attached to the matching option: opt-poly to the broken line, opt-fit (the correct option) to the line through the origin, opt-first to the line through the origin and (1 s; 0,6 m).
- All three figures use the prompt's data, `CART` = (1…6 s; 0,6, 0,8, 1,6, 2,1, 2,4, 2,9 m), on the same axes. I checked this in figures.py and in the shots fig-2…4.
- opt-poly: the segment slopes are 0,2, 0,8, 0,5, 0,3 and 0,5 m/s, the same as the feedback. The line starts at the first point and does not pass through the origin, which matches the option text.
- opt-fit: the line from (0,0) to (7 s; 3,5 m) has k = 0,50 m/s. Three points lie above it and three below, and it passes through none of them, as the caption and feedback say. The RMS deviation I recomputed is 0,12 m.
- opt-first: the line from (0,0) to (5,83 s; 3,5 m) has k = 0,600 m/s and passes through (1 s; 0,6 m). Every other point lies below it, as the caption says. The RMS deviation is 0,44 m, about four times 0,12 m, as the feedback says.
- The figures add no verdict, so the prediction is not given away.
- The content hash was the same at the start and the end.
