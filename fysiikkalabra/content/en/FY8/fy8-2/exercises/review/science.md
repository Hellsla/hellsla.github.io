VERDICT: PASS
CONTENT-HASH: 25ee71bcdeb03532

## Blocking

## Polish

## Checked
- Delta only: L1-01 (replaced), L3-02 (turned into a reasoning task) and answers.py. The hash was 25ee71bcdeb03532 at both the start and the end.
- I recomputed both tasks in one script (scratchpad rc.py):
  - L1-01: 4.50e-19 J / 1.602e-19 J/eV = 2.809 eV, rounded to 2.81 eV. answers.py also gives 2.808989.
  - Three significant figures is right, and tolerance 0.02 is fine.
  - The photon is at 441 nm, so the "visible" claim in the reasonableness check is right.
- L3-02 numbers:
  - hc/λ = 0.0827 eV (82.7 meV), which lies inside the given 0.08–0.5 eV.
  - 1.7/0.5 = 3.4 supports "more than three times".
  - The ratio check holds: 1.7/0.083 ≈ 20.6 and 15 000/730 ≈ 20.5.
- L3-02 physics: it uses the exact-match absorption condition of the lesson. "No vibrational gap matches a visible photon" is a fair simplification (C). The task gives every datum the model answer uses.
- The text-task fields (unit "", tolerance 0.02) follow the set's pattern, and answers.py rightly gives no number.
- The numbers and claims are the same as in the Finnish set.
