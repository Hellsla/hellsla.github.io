VERDICT: PASS
CONTENT-HASH: a8642f37b24ee20c
SCOPE: delta added-exercise from d972efe1d484b07f base a8afc1694213

## Blocking

## Polish
- exercises.json (fy1-1-L1-11, option $10^{4}$) — "neljä askelta" names the miscount but not where four comes from; a student may not recognise the slip. Optional: "eksponentit luettiin väärin (esim. $10^{-6}$:sta $10^{-10}$:een)".

## Checked
- Round-1 blocker fixed: option $10^{8}$ now names the error (atom taken as $10^{-12}\,\text{m} = 1\,\text{pm}$) and computes its consequence $N = 7\cdot10^{7}\approx10^{8}$; the wrong "melkein ytimen kokoinen" claim is gone.
- Round-1 polish fixed: every wrong option names a reasoning error ($10^{4}$ exponent miscount, $10^{5}$ mantissa 7 dropped instead of rounded up, $10^{8}$ wrong atom size).
- Recomputed: $N = 7\cdot10^{-5}/10^{-10} = 7{,}0\cdot10^{5}$, mantissa 7 → $10^{6}$; R1 holds (7 outside 2,5…3,5).
- R2: extremes $5\cdot10^{-5}/1{,}1\cdot10^{-10} = 4{,}5\cdot10^{5}$ and $10^{-4}/0{,}9\cdot10^{-10} = 1{,}1\cdot10^{6}$, both $10^{6}$; ranges defensible (hair 50–100 µm, H atom ≈ $10^{-10}\,\text{m}$).
- $10^{4}$ feedback: implied atom $7\cdot10^{-5}/10^{4} = 7\cdot10^{-9}\,\text{m}$, 70 × the H atom: right.
- $10^{5}$ feedback: ratios $10^{6}/7\cdot10^{5} = 1{,}4$ and $7\cdot10^{5}/10^{5} = 7$: right.
- Exactly one correct option, matching `answer`; solution solves $N = d_\text{hius}/d_\text{atomi}$ symbolically first, Järkevyys is a real range check.
- answers.py assertion matches my values; inside FY1 scope (powers of ten, ratio).
- Options are short ($10^{n}$ kpl) and fit 360 px.
- Hash the same at start and end.
