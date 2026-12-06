VERDICT: PASS
CONTENT-HASH: e0780dd22ec79110

## Blocking

## Polish
- content/fi/FY1/fy1-2/exercises/exercises.json:205 (fy1-2-L2-09) — The task says the signal travels "korkeintaan valon nopeudella" but asks how far light itself travels, while solutions.md calls uniform motion at $c$ "tehtävän oletus". The two are consistent, but the solution could add one clause: on a real chip the signal is slower, so $10^{-1}\,\text{m}$ is an upper limit.

## Checked
- Round-1 blocking finding is fixed. The reason "$s = c\cdot3{,}2$" now reads "noin $2{,}5$ kertaa Kuun etäisyys", and $9{,}6\cdot10^{8}/3{,}84\cdot10^{8} = 2{,}5$ is right.
- Round-1 polish is done: the Järkevyys line now compares the distance with "piirilevyn mitat", and the garbled sentence now reads "Tavallisen tietokoneen prosessorin taajuus on välillä $2{,}5\ldots4{,}0\,\text{GHz}$".
- Recomputed: $s = c/f = 2{,}998\cdot10^{8}/3{,}2\cdot10^{9} = 0{,}0937\,\text{m}$. Its mantissa 9,4 gives $10^{-1}\,\text{m}$, and R1 holds. The extremes at 4,0 GHz and 2,5 GHz give 0,075 m and 0,120 m, both $10^{-1}$ (R2). answers.py runs and its asserts hold.
- Each distractor follows from a named error, and its consequence is computed correctly:
  - km/s left unconverted gives $9{,}4\cdot10^{-5}$, so $10^{-4}$.
  - G taken as $10^{10}$ gives $9{,}4\cdot10^{-3}\,\text{m}$, so $10^{-2}$.
  - G taken as $10^{8}$ gives $0{,}94\,\text{m}$, so $10^{0}$.
- Reasons: exactly one is correct ($s = c/f$). The unit check for $cf$ ($\text{m/s}^2$) is right. $t = 1/f = 3{,}1\cdot10^{-10}\,\text{s}$ and $94\,\text{mm}$ are right.
- solutions.md:82 diff: dropping the middle "$= 3{,}2\cdot10^{9}\,\text{Hz}$" changes no number.
- The 360 px layout passed in the deterministic checks.
