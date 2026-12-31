VERDICT: PASS
CONTENT-HASH: 9432198b478d996d

## Blocking

## Polish

## Checked
- batch delta review: only the change to the last two assertions of tests/sims/fy8-7.json was reviewed; text, simulation and model are unchanged since the previous PASS and were not read again.
- Expected values (3 and 1) and tolerances are the same. Each step must now be drawn before the next, and an unfinished sequence gives null, so neither assertion is looser and each tests its note. test_sims.py passes.
