VERDICT: PASS
CONTENT-HASH: 861e966bb618aa24

## Blocking

## Polish
- content/fi-easy/FY3/fy3-1/inquiry.json:124 — still open: visible Experiment 1 names prediction 1, which is folded as optional — make `pred-1` non-optional or drop the reference.
- content/fi-easy/FY3/fy3-1/inquiry.json (`johtopaatos`) — still open: the conclusion is not marked core — add `"core": true`.

## Checked
- Read: the delta packet (diff and previous report), not the whole chapter.
- Diff: the howto limit 70 N to 20 N; the earlier finding is resolved.
- sim.js arrow lines (grep): length proportional to G with a 3 px floor at a 110 px / 750 N scale, so the floor is about 20 N; the new limit is right.
- The two carried findings were re-checked against the `pred-1`, `exp-1` and `johtopaatos` flags and the intro line.
- Captures not opened; simulation not run; exercise set not judged.
