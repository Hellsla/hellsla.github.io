VERDICT: PASS
CONTENT-HASH: 81d0ee2d0e9d0bb0

## Blocking

## Polish
- inquiry.json, exp-1 intro: "kirjaa mittaus" still calls a simulation reading a measurement, while the changed prompts say "simulaation lukemat". Suggest "kirjaa lukemat".

## Checked
- batch delta review: the summary's added condition for a_max = μ0·g (level road, other horizontal forces ignored) is right and agrees with the theory, the formula section and the guardrail. Both changed prompts match their criteria and model answer; all numbers in exp-1 and exp-2 are model values. Recomputed with a = 9.0 m/s², t_r = 1.0 s: s_r 13.9 and 27.8 m, s_j 10.7 and 42.9 m, s_p 24.6 and 70.6 m, impact speed from 60 km/h with 25 m: 40.7 km/h. The five figure lines change only label colours (git diff); no number or arrow moved.
