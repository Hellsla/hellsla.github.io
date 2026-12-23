VERDICT: PASS
CONTENT-HASH: 4389af6c23f66a03

## Blocking
(none)

## Polish
- figure fy1-3/pendulum-dots — the axis numbers show 12 and 13 but the description says 12,0 and 13,0 — draw them with one decimal.
- solutions.md:302 (L1-10, repeated) — the check with the density 998,2 kg/m³ brings density back into the solution — drop the sentence.

## Checked
- Delta review: solutions.md changes were read from the branch's git diff against origin/main (the packet hides them).
- L2-05: mean 145,61 s / 8 = 18,20125 s, so T = 1,820 s ± 0,015 s; answer 1,82 s fits the new line that only the mean goes in the field.
- L2-07: N ≥ 0,2 / (0,01 · 1,5) = 13,3, so 14; N = 13 gives 1,03 % and N = 14 gives 0,95 %. `exact` is right: a smallest whole number has no tolerance.
- L3-06: t = 730 km / c = 2,435 ms, 60 ns / t = 0,002464 %, c · 60 ns = 18 m, ratio about 40 600. ”Neutriinot näyttivät saapuvan 60 ns aikaisemmin kuin valo” has the right sign and agrees with the solution.
- L3-06 Järkevyys: the new closing sentence is right; the timing had to be verified before the result could be trusted.
- L3-01 Periaate: ”jakamalla virhe oikealla ajalla” matches the formula, −0,06 s / 3,50 s = −1,714 %.
- pendulum-dots (generated from figures.py): dots at 12,2, 12,4, 12,6, 12,7 and 12,9 s on the 0,1 s marks; half-range 0,35 s; no mean or range drawn.
- answers.py runs, and every number agrees with exercises.json.
- Hash the same at the start and the end.
