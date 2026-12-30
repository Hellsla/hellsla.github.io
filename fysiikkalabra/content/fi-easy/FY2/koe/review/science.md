VERDICT: PASS
CONTENT-HASH: e10b8a495207f0db

## Blocking
None.

## Polish
- Carried from the earlier reports, outside this delta (C): k6 d) criteria 2 (timing) and 6 (wind is not steady) lie close to each other; k4 e) "Ero on todellinen vain, jos ..."; k1 j) radiation balance terms.
- Carried: k4 e) criterion 2 is worded differently from fi ("cannot be sure"); physically equivalent.

## Checked
- Delta over the previous PASS (hash 104f4ac3e4355835): one sentence in the sanity check of the solution of k2 b), "Yön aikana lataus ehtii hyvin." → "Lataus ehtii hyvin valmistua yön aikana." The rest of the diff is empty.
- The claim is unchanged and correct: a charging time of about 3.9 h fits well within a night. It now says explicitly that the charging finishes.
- Recomputed: battery 0.60 · 64 kWh = 38.4 kWh; grid 38.4 / 0.90 ≈ 42.7 kWh; time 42.7 / 11 ≈ 3.88 h ≈ 3 h 53 min (the answer's "noin 3 h 50 min" fits); 11 kW · 4 h = 44 kWh, close to 42.7 kWh. All agree with the solution.
- Read: the diff and the solution of k2 b)–d) with its common mistakes. The other tasks were not judged again.
- Not checked: the rendered page.
- `practice.py check FY2/koe`: OK, 7 tasks, 120 points.
