VERDICT: PASS
CONTENT-HASH: b25e5ebb3177a5c3

## Blocking

## Polish

## Checked
- The key of L3-01 changed from 1.9 to 1.855, its tolerance from 5 % to 2 %, and its Answer line, during the review (commits 4cde7836f5 and c8fafb9f9a); this report is for the later version.
- L3-01 recomputed: 0.5 · 1.0·10¹⁹ · hc/(550 nm) = 1.806 J, a lower limit, so "at least 1.9 J" is the right rounding with two figures, and the reason given is right.
- Answer check read in templates/virhe.js and scripts/answers_shown.py: the shown answer 1.9 J gives half a unit of 0.05, so 1.805 to 1.905 J passes: the limit 1.806, 1.81 and 1.9 are accepted, 1.8 is not.
- Mistake value 3.612 J (every ion lifted) recomputed; its feedback is right.
- answers.py: 1.806 + 0.049 = 1.855 agrees with the stored key; nothing else in the set changed.
