VERDICT: PASS
CONTENT-HASH: c6652eb023bede89
SCOPE: delta added-exercise from d972efe1d484b07f base a8afc1694213

## Blocking
- none

## Polish
- exercises.json fy1-1-L1-11, option 10^8 feedback — "melkein ytimen kokoinen" is wrong: 7·10^-13 m is about 70 times the nucleus (10^-15…10^-14 m). Fix: "yli sata kertaa pienempi kuin vetyatomi, ydintä paljon suurempi mutta atomia paljon pienempi".
- Same exercise, wrong options 10^2, 10^4, 10^8: the feedback computes the consequence (the atom size it would need) but names no faulty reasoning. Fix: for 10^4, "kymmenpotenssien eron laskeminen väärin: eksponenttien -5 ja -10 välillä on viisi askelta, ei kaksi"; for 10^8, "ero laskettu väärin toiseen suuntaan" or similar, if the plan wants a nameable error.
- Context overlaps lightly with L1-05 (hair 7·10^-5 m); acceptable, since the question differs (a count along a line).

## Checked
- Level 1: one division and a rounding to a power of ten, values given, no repeat of the worked example (atom : proton ratio).
- Assumption ranges (hair 5·10^-5…10^-4 m, atom 0,9…1,1·10^-10 m) are defensible; the reference 7·10^5 has mantissa 7, outside 2,5…3,5 (R1), and the extremes 4,5·10^5…1,1·10^6 all round to 10^6 (R2).
- Wrong-option arithmetic checked: 7·10^-7 m is 7000 times the atom, 7·10^-9 m is 70 times, 7·10^-13 m is about 143 times smaller.
- The solution follows the seven steps: given, principle, symbolic N = d_hius/d_atomi, estimate, precise calculation, answer, check.
- Task text: situation first, question last; "suuruusluokka" is defined in the task, which suits the fi-easy language.
- Short options and feedback fit 360 px. The solution lines are short.
- Set fit: 11 level 1 exercises, kinds mixed (concept, model, reasoning), progression not harmed.
