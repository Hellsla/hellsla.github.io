VERDICT: PASS
CONTENT-HASH: 29d577a00a4f375b

## Blocking

## Polish
- content/fi/FY4/fy4-2/exercises/exercises.json (L1-10, option $10^{0}\,\text{m}$ feedback) — the check still uses $10\,\text{m}$ for an option that means about $1\,\text{m}$. The numbers are right ($\sqrt{2 \cdot 2{,}8 \cdot 10} \approx 7{,}5\,\text{m/s}$). Optional: "jopa $10\,\text{m}$:n matkalla".

## Checked
- Round 1 blocker fixed: the $10^{2}$ feedback now argues over the whole $25\,\text{s}$ run ($35\,\text{m/s} \cdot 25\,\text{s} \approx 875\,\text{m}$). That is consistent with the uniformly accelerated model and with the correct option.
- Recomputed: $a = 2{,}8\,\text{m/s}^2$, $s = \tfrac12 v t = 875\,\text{m}$, so $10^{3}\,\text{m}$ (mantissa $8{,}75$, clear of the $2{,}5\ldots3{,}5$ band). $t = 22\ldots28\,\text{s}$ gives $770\ldots980\,\text{m}$, the same decade.
- Wrong options: $2{,}8$ is in $10^{0}$, $70$ in $10^{2}$, and $2{,}19\cdot10^{4}$ in $10^{4}$. Each matches its option, and exactly one option is correct.
- solutions.md L1-10 Järkevyys now explains the real runway length with safety margin. The physics is right.
- answers.py runs and its asserts hold.
- Hash 29d577a00a4f375b at start and end.
