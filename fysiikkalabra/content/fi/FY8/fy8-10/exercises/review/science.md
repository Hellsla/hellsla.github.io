VERDICT: FAIL
CONTENT-HASH: cc7465fe5c5bec2c

## Blocking
- exercises/solutions.md:943 — A (quantitative): "$20\,\mu\text{g}$, noin pölyhiukkasen massa" is wrong by orders of magnitude. A dust particle of $10\ldots100\,\mu\text{m}$ has a mass of about $10^{-12}\ldots10^{-9}\,\text{kg}$ ($1\,\text{ng}\ldots1\,\mu\text{g}$). $2\cdot10^{-8}\,\text{kg}$ is the mass of a fine sand grain about $0{,}3\,\text{mm}$ across ($\approx 4\cdot10^{-8}\,\text{kg}$). — Fix: compare with "pienen hiekanjyvän massa" or another object of about $10^{-8}\,\text{kg}$.

## Polish
- exercises/exercises.json:339 (feedback of the $10^{-11}$ choice) — the feedback gives a year as $3{,}16\cdot10^{7}\,\text{s}$, but the solution uses $3{,}15\cdot10^{7}\,\text{s}$. Use one value in both.
- Carried over from round 1: the answers.py:49 comment (216,6 → 214,7) and the L3-06 tolerance wording.

## Checked
- Delta: only `fy8-10-L2-10` was added. $E = Pt$ and $m = E/c^2$ fit the slot (mass–energy equivalence) and the lesson's notation. Level 2 fits: two steps and a time conversion.
- Recomputed: $E = 60 \cdot 3{,}15\cdot10^{7} = 1{,}89\cdot10^{9}\,\text{J}$ and $m = 2{,}10\cdot10^{-8}\,\text{kg}$ (2,11·10⁻⁸ with 365 d or 365,25 d). Mantissa below 3, so the decade is $10^{-8}$. The range 55…65 W gives 1,9…2,3·10⁻⁸, the same decade.
- Distractors recomputed. Wh taken as J: $5{,}26\cdot10^{5}$, $m = 5{,}85\cdot10^{-12}$, decade 10⁻¹¹. $E/c$: $6{,}3$, decade 10¹. $Ec^2$: $1{,}7\cdot10^{26}$, decade 10²⁶. Each feedback names the error correctly. Exactly one choice is correct.
- The task says "palaa yhtäjaksoisesti vuoden", so the time is the full year, as the solution assumes.
- The solution solves $m = Pt/c^2$ symbolically first, then the head estimate and then the precise substitution with units.
- `answers.py` guard `_oom_fy8_10_L2_10` checks the same decades. The script runs and prints the unchanged keys.
- `reviews.py hash fy8-10 --exercises` gave cc7465fe5c5bec2c at the start and at the end.
