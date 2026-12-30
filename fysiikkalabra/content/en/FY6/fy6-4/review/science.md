VERDICT: PASS
CONTENT-HASH: a17d38e0c363125e

## Blocking
None.

## Polish
- inquiry.json:112 (with assets/sims/fy6/fy6-4/sim.js, `kk`) — above a total current of 0.6 A all dot speeds are scaled down together, so in parallel the dots of branch 1 slow down when R2 is made smaller although I1 is unchanged; the readings stay right and the suggested experiment values (at most 0.18 A) are not affected — add one sentence to the howto: compare speeds within one picture, read sizes from the meters.

## Checked
- Delta review of 117.4: only the changed lines were judged, in context. The rest stands on the PASS of version a136957f0d715a14.
- New exit question recomputed from its text: 90 and 45 ohm in parallel 30 ohm, whole circuit 90 ohm, 0.10 A, 3.0 V, 66.7 mA. Agrees; negligible internal resistance is stated; the named mistake (9.0 V : 45 ohm = 0.20 A) is a real one.
- Scope: series and parallel connection and Ohm's law only.
- Numbers of the changed files compared across fi, en and fi-easy by script: no difference.
