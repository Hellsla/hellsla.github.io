VERDICT: PASS
CONTENT-HASH: f7f00d0414496228

## Blocking

## Polish
- content/en/FY8/fy8-9/exercises/solutions.md:247 (fy8-9-L2-05 Answer) — With the corrected scatter, the numbers give about 9 %, not 8 %: √72/64 = 13.3 % and 13.3 %/1.49 = 8.9 %. The scatter of the start count (√291 ≈ 17, that is 6 % of 283) is also left out. "About ±8 %" is still a fair order of magnitude, so this is not an error. — Write "about ±9 %", or say that only the end point's scatter is counted.

## Checked
- Diff only: the solutions.md text of L2-05 (Answer) and L3-04 (Reasonableness). No answer, tolerance or answers.py line changed.
- L2-05: the table gives 72 pulses at 320 s. With background 8 the net count is 64. The scatter now comes from the measured count, √72 ≈ 8.5. The relative scatter is taken against the net count, 8.5/64 ≈ 13 %. This is physically right, and it corrects the earlier √(net) shortcut (the Poisson scatter belongs to the measured count). ln(283/64) = 1.487, and T½ = 149.2 s agrees with answers.py 149, tolerance 0.06.
- L3-04: the table gives 55.9 MBq at 120 h and 32.8 MBq at 168 h. The ratio is 1.704, and T₂ = 48 h·ln 2/ln 1.704 = 62.4 h ≈ 2.6 d. Main result: 2.683 d. "Almost the same" is a more accurate wording than the earlier "the same" for a 3 % difference.
- I recomputed both in one script with my own formulas. The results agree with answers.py and the solutions.
- The hash was f7f00d0414496228 (`--lang en`) at the start and at the end.
