VERDICT: PASS
CONTENT-HASH: 6208a74f43bed2d5

## Blocking

## Polish
- content/en/FY8/fy8-9/exercises/solutions.md:247 (fy8-9-L2-05 Answer) — Only the end point's scatter is counted. If the start count's scatter is added (√291 ≈ 17, about 6 % of 283), the result is about ±10 %. "About ±9 %" is right for the end point alone and is still a fair estimate. — Optionally add "counting only the end point's scatter".

## Checked
- Delta only: one solutions.md line (L2-05 Answer), where "±8 %" became "±9 %". No answer, tolerance, task text or answers.py line changed.
- I recomputed the figures in one script: √72/64 = 0.1326, ln(283/64) = 1.4866, and 0.1326/1.4866 = 0.0892, which is ±8.9 % ≈ ±9 %. The new value is right, and it resolves my earlier polish item.
- The same script gives T½ = 320 s·ln 2/ln(283/64) = 149.2 s. This agrees with answers.py line 25 (149 s), and the solution's chain is unchanged.
- The Poisson scatter is taken from the measured (gross) count and set against the net count. This is physically right.
- The hash was 6208a74f43bed2d5 (`--exercises --lang en`) at the start and at the end, the same as in the packet.
