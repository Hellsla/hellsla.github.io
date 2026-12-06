VERDICT: PASS
CONTENT-HASH: 1a0b5a057d0d1bcc
SCOPE: delta added-exercise from c060a083accc6da4 base a8afc1694213

## Blocking

## Polish
- content/fi/FY1/fy1-1/exercises/solutions.md (fy1-1-L1-11, Arvio päässä) — $7\cdot10^{-5}$ is still rounded to $10^{-4}$ in the head estimate with no reason given. The reason ("kerroin 7 > 3") appears only in the next step. — Add the reason here as well.

## Checked
- Round-1 blocking finding is fixed: the "melkein ytimen kokoisen" claim is gone. The $10^{8}$ feedback now names the error (atom taken as $10^{-12}\,\text{m} = 1\,\text{pm}$ instead of $100\,\text{pm}$), and its result is right: $7\cdot10^{-5}/10^{-12} = 7\cdot10^{7} \approx 10^{8}$.
- Recomputed: $N = 7\cdot10^{-5}/10^{-10} = 7\cdot10^{5}$. The mantissa 7 gives $10^{6}$ (R1: 7 lies outside 2,5…3,5). The extremes $4{,}5\cdot10^{5}$ and $1{,}1\cdot10^{6}$ both give $10^{6}$ (R2). answers.py runs and its assert holds.
- $10^{4}$ feedback: an atom of $7\cdot10^{-9}\,\text{m}$ is 70 times the given one, and the counted step difference is wrong (4 counted instead of 6). Both statements are right.
- $10^{5}$ feedback: the mantissa was read as the order of magnitude. The factors are right ($10^{6}/7\cdot10^{5} = 1{,}4$ and $7\cdot10^{5}/10^{5} = 7$), and the feedback follows the glossary's limit of 3.
- Each wrong option comes from an error that can be named. Exactly one option is correct.
- The assumption ranges hold up (hair $5\cdot10^{-5}\ldots10^{-4}\,\text{m}$, H atom $0{,}9\ldots1{,}1\cdot10^{-10}\,\text{m}$).
- The solution states the model $d_\text{hius} = N d_\text{atomi}$ and solves it in symbols first. The reasonableness check is a real one.
- The 360 px layout passed in the deterministic checks.
