VERDICT: PASS
CONTENT-HASH: c4c75127f5a736bc

## Blocking

## Polish
- exercises.json:186 (L2-04) — the stored key 357.8 with ±2 % accepts 350.6 to 365.0 nm, so a value 4 % below the limit also passes — acceptable, since the key is placed so that 365 nm fails.

## Checked
- The key of L2-04 changed from 364 to 357.8 during the review (commit 4cde7836f5); this report is for the later version.
- L2-04 recomputed: hc/(3.40 eV) = 364.70 nm, rounded down to 364 nm because the question is a maximum. The check accepts 364 and 364.7 and does not accept 365. Text, solution and answers.py agree.
- The 365 nm in another task's Reasonableness step is the series limit rounded normally, not an "at most" answer; no contradiction.
- New `mistakes`: 91.18 nm is the ground-state limit, -2.72 eV is 13.6/5; each feedback fits its value.
- Changed wording: "the first two classes cover the distances below 0.10 nm" and "there are 3 2p orbitals" are right.
