VERDICT: PASS
CONTENT-HASH: d4daf68bdbf21366
SCOPE: delta comments,numbers from f962c7362a12d05a base 8a5cf65

## Blocking

## Polish
- lessons/FY8/fy8-13/lesson-answers.py:66 (siirto) — the comment now says 1,00 m, 3,00 m and 12,0 mm, but the code still writes `1.0 / 3.0` and `12 / 6.0`. The value is the same. Write `1.00 / 3.00` and `12.0 / 6.00` if the code should match the task text.
- sim.js:1035 (meter) — carried over from round 1: the window sits about $0{,}2$ m nearer the source than the $r$ mark. This affects only the picture.

## Checked
- The diff changes only the siirto task (prompt, hint 2, two mistake feedbacks, solution) and a comment in lesson-answers.py. Every change is a significant-figure notation; no physics changed.
- I recomputed the task from its text with my own formula, $H = \dot{H}_1 (r_1/r_2)^2 (1/2)^{d/d_{1/2}} t$: $1800 \cdot \tfrac{1}{9} \cdot \tfrac{1}{4} \cdot 0{,}25 = 12{,}5\,\mu\text{Sv}$. This matches the answer 12.5 (tolerance 2 %).
- I recomputed the mistakes the same way: linear distance 37,5, one halving 25,0, lead left out 50,0, minutes not converted 750. All four match the listed values, and each feedback gives the right reason.
- The Vastaus line now bases its three figures on the data, which all have three figures. The 15 min the task sets is exact (house rule P7). This resolves my round-1 polish item: a student who rounds to three figures gets exactly 12,5 and is inside the tolerance.
- The solution keeps the symbolic-first order and its conversions (1,80 mSv/h → 1800 µSv/h, 15 min → 0,25 h). In the Sijoitus chain, $12{,}0\,\text{mm}/6{,}00\,\text{mm} = 2$ and $(1{,}00/3{,}00)^2 = 1/9$ are correct.
- Hint 2 and the feedbacks use the same values as the prompt; prompt, hints, feedback and solution are consistent.
- The inverse-square condition (a small source, little attenuation in air) is still stated in the Periaate.
- The content hash was d4daf68bdbf21366 both at the start and at the end of the review.
