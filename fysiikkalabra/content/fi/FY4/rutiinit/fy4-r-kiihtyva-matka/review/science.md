VERDICT: PASS
CONTENT-HASH: ee5b7db1dbb58d18

## Blocking

None.

## Polish

- Context `kelkka`: up to 3.00 m/s² for 8.00 s gives 86 km/h, and 49 of 100 rows end above 45 km/h. Acc 1.00–2.50 and t 3.00–6.00 would keep it at 54 km/h or below.
- Context `raitiovaunu`: the top final speed, 84 km/h, is high for a city tram.

## Checked

- Delta, earlier Blocking 1 fixed: `pyora` is now acc 0.500–0.800, t 3.00–8.00 and from rest acc 0.500–1.00, t 5.00–10.0. The highest final speeds in the new table are 45 and 36 km/h. All 600 rows recomputed again.
- Every hand-computed test (8) recomputed from my own formulas with exact fractions: all match.
- All 600 rows recomputed the same way: answer, sn and every error value agree. No error value lies within the 2 % answer tolerance (closest 7.1 %).
- Car final speeds are at most 130 km/h, which is possible.
- Formula s = v₀t + ½at² and its area reading are right. "Half of the distance at the final speed" is right for a start from rest.
- Each feedback names the error that gives its value. fi, en and fi-easy agree.
- The picture and its alt text changed during the review; I judged the new version. Rectangle and triangle under a straight line from v₀ to v, consistent with the solution. The variant from rest has no picture, which is right.
