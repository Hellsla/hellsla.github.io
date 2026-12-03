VERDICT: PASS
CONTENT-HASH: 4ff3f721fe80c18c

## Blocking

## Polish
- content/fi/FY1/sovella/solutions.md fy1-s2 a) point 4: this is carried over from round 0 and not yet changed. "Ero 0,33 s voi olla kokonaan mittausvirhettä" is unlikely with hand timing of about 0,1 s. Most of the difference more likely comes from the push and the lowered ramp, which point 1 already covers. Suggested wording: "ilman epävarmuusarviota ei tiedetä, onko ero mittausepävarmuutta suurempi".

## Checked
- Delta review. Since the version I passed (792cce79689fef67, commit faf35f81d3), the only change is one sentence in solutions.md, fy1-s2 a) point 3. "ihmisen reaktioaika vaihtelee noin 0,1–0,2 s" became "käsin otetun ajan epävarmuus on noin 0,1–0,2 s". tasks.json, answers.py and figures.py are unchanged.
- The new wording is physically better. A hand-timed interval has two reaction errors, one at the start and one at the stop. Their typical size (about 0,1–0,2 s) is the uncertainty of the measured time; the reaction time itself is not what varies. The wording also agrees with:
  - the half-ranges of the repeats in b): 0,08 s and 0,07 s;
  - b)'s Järkevyys line, "toistojen vaihtelu, noin 0,1 s, on käsin otetun ajan reaktioajan luokkaa".
- The point's fix ("sadasosasekunnin tarkkuudella ja arvioidaan epävarmuus toistojen vaihtelusta") agrees with b)'s answer format (2,37 ± 0,08) s. My round-0 polish point on this sentence is resolved.
- I recomputed every number in one script and compared it with answers.py. They match:
  - s1: 0,80 m/s read from the line; least-squares fit 0,7993 m/s; intercept −0,160 m; 7,83 m at 10 s.
  - s2: means 2,37 s and 2,40 s; half-ranges 0,08 s and 0,07 s; difference 0,03 s; standard errors of the means 0,031 s and 0,025 s.
- Rubric points, scope, "Hyväksytään myös" and the data-honesty notes are unaffected by the change.
- The content hash was 4ff3f721fe80c18c at the start and at the end.
