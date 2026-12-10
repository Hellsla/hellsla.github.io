VERDICT: PASS
CONTENT-HASH: c395bf7162fdf0e4
SCOPE: delta added-exercise from bf5ae79a8c20ac83 base 7c23a78e2fbb

## Blocking

## Polish
- content/fi/FY4/fy4-8/exercises/exercises.json (L1-10, correct-choice feedback) — "energiaperiaatteen mukaan $mgh = \tfrac12 mv^2$". The solution's Periaate (correctly) calls this mechanical energy conservation ($W = 0$). Use the same name in both: "mekaanisen energian säilymislain mukaan".
- exercises.json (L1-10, option $10^{2}\,\text{m/s}$ feedback) — "$gh = 9{,}81 \cdot 5{,}0 \approx 49\,\text{m/s}$" attaches m/s to a quantity whose unit is m²/s². Since it describes the student's slip, this is fine, but "luku $49$ luetaan nopeudeksi" would be cleaner.

## Checked
- Only L1-10 was added (exercises.json, solutions.md, answers.py lines).
- Recomputed: $v = \sqrt{2gh} = \sqrt{98{,}1} = 9{,}90\,\text{m/s}$ → $10^{1}\,\text{m/s}$. R1 holds (mantissa $9{,}9$). R2 holds: $h = 4{,}5\ldots5{,}5\,\text{m}$ gives $9{,}40\ldots10{,}4\,\text{m/s}$, all $10^{1}$.
- Wrong options: $\sqrt{h} = 2{,}24$ → $10^{0}$; $gh = 49$ → $10^{2}$; $gh$ with $h = 500$ → $4{,}9\cdot10^{3}$ → $10^{4}$. All match their options. The checks $h = v^2/2g = 0{,}25\,\text{m}$ and $49 \cdot 3{,}6 \approx 180\,\text{km/h}$ are right.
- The model's conditions are stated in the task (from rest, air resistance neglected), and the mass cancels as in the lesson brief.
- Exactly one choice is correct. The solution has its assumptions, the symbolic $v = \sqrt{2gh}$, the estimate, the exact calculation and a range check. The skipped decade $10^{3}$ is allowed (options 10–100 apart).
- Hash c395bf7162fdf0e4 at start and end.
