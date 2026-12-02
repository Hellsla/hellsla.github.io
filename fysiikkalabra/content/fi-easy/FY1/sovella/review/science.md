VERDICT: PASS
CONTENT-HASH: cbfaa47f63e3946a

## Blocking

## Polish
- content/fi-easy/FY1/sovella/solutions.md fy1-s2 a) kohta 4: "Ero 0,33 s voi olla kokonaan mittausvirhettä" (carried from round 0, unchanged). With a hand-timing uncertainty of 0,1–0,2 s, the difference more likely comes from the push and the lowered ramp (kohta 1). Suggest "ilman epävarmuusarviota ei tiedetä, onko ero epävarmuutta suurempi".

## Checked
- Delta since the PASS for 3584078bb3837b3a: `git diff` from the previous report's commit to HEAD changes one line only, in content/fi-easy/FY1/sovella/solutions.md (fy1-s2 a, kohta 3). No other file of the set (tasks.json, answers.py, figures.py) changed.
- Physics of the change: "Ihmisen reaktioaika vaihtelee kuitenkin noin 0,1–0,2 s" became "Käsin otetun ajan epävarmuus on kuitenkin noin 0,1–0,2 s". The new wording is more correct (B to C). Reaction time is about 0,2 s, but a hand-timed interval has reaction delays at both start and stop, and they partly cancel. So the uncertainty of the timed interval, not the reaction time itself, is what makes the millisecond digits meaningless. 0,1–0,2 s is a sound magnitude for hand timing.
- Consistency: the new line matches the Finnish original (content/fi/FY1/sovella/solutions.md line 114, which passed) and fy1-s2 b). In b), the half-ranges are 0,08 s and 0,07 s, and Järkevyys says the scatter of about 0,1 s is on the scale of the reaction time. The fix (hundredths, plus an uncertainty from the repeats) agrees with the units_precision criterion of b). The earlier Polish point on kohta 3 (no uncertainty stated in the fix) is resolved, because the fix now names the uncertainty estimate.
- No number changed: answers.py output in the packet (0,80; 0,7993; −0,1601; 7,83; 2,37; 2,40; 0,08; 0,07; 0,03) is the same as in the previous report's recomputation. practice.py check is OK.
- Rubric: fy1-s2 a) criteria are unchanged and still accept kohta 3 as a valid flaw with a valid fix. Points still add up to 8, 15 in total.
- Scope stays within FY1 (measurement reliability).
- `practice.py hash FY1 --lang fi-easy` was cbfaa47f63e3946a at the start and at the end.
