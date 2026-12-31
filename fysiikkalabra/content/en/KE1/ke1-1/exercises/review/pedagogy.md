VERDICT: FAIL
CONTENT-HASH: 9aa2c8040ff74cf7

## Blocking
- exercises.json:242 — `ke1-1-L2-01` has `"unit": "lasillista"`, so the English page shows a Finnish word beside the input, in its aria-label and in the answer ("9 lasillista"), while the solution says "glasses"; a learner cannot read it and typing "9 glasses" does not match it — use "glasses". `check_i18n.py` keeps units identical unless `WORD_UNIT` lists them, so add `lasillista` there (a shared script change), or choose a unit it already translates in all languages.

## Polish
- exercises.json (`L2-03` choice) — "Both exactly as carefully" — "Both with exactly the same care".

## Checked
- The other tasks are answerable from the English text and figures.
- Feedback and solutions are clear and complete.
- No answer is disclosed.
