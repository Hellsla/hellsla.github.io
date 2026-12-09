VERDICT: PASS
CONTENT-HASH: b3b3b2a98988051f
SCOPE: delta added-exercise from 6686402cbc67b037 base 16be6589b711

## Blocking

## Polish
- exercises.json L1-12, choice $10^{24}\,\text{N}$ — the value $7{,}2\cdot10^{23}\,\text{N}$ rounds to the decade $10^{24}$ only under the factor-3 rule. The feedback could say so in a few words ("kerroin 7,2 on yli 3"), so the student sees why this option is labelled $10^{24}$.

## Checked
- Hash b3b3b2a98988051f at the start and the end. I judged only L1-12.
- Physics: Newton's law of gravitation with $r$ measured from Earth's centre. The circular-orbit assumption is stated. The intermediate $g = \gamma M/r^2$ is named as the field strength at the Moon's distance, which is consistent with the brief's $\gamma Mm/r^2 = mv^2/r$.
- Recomputed in one script:
  - $F = 1{,}981\cdot10^{20}\,\text{N}$ (decade $10^{20}$)
  - $g = 2{,}696\cdot10^{-3}\,\text{m/s}^2$
  - extremes 1,89 and 2,05·10²⁰ N
  - the check $mv^2/r$ at 1020 m/s: 1,99·10²⁰ N
  - the mental estimate $7\cdot6\cdot7/16 = 18{,}4$
- Distractors recomputed:
  - $r\times10$: 1,98·10¹⁸
  - $r/10$: 1,98·10²²
  - $m\cdot9{,}81$: 7,2·10²³
  - Each feedback names its error correctly.
- Exactly one option is correct. "Sata triljoonaa newtonia" $= 10^{20}$ is right.
- answers.py asserts match the reference and the extremes.
