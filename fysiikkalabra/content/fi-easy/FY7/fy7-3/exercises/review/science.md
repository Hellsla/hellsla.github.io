VERDICT: PASS
CONTENT-HASH: fb033420de7b94f7

## Blocking

## Polish
- solutions.md:205 (L3-04 Vastaus) — "kulmissa on kaksi" is wrong: the table's angles have three significant figures (17,5°) — name the height 4,0 cm and the currents (1,0 A) as the limiting data.
- solutions.md:255 (L2-09) — the drawn fit has the intercept 0,035 mT, so the line starts only approximately at the origin — write "lähtee likimain origosta".
- solutions.md:70 (L1-08 Kaava) — the last row is a tautology — simplify it to $\dfrac{2\pi r N}{l}$.
- solutions.md:85 (L1-09 Arvio päässä) — "noin $10^{-3}\ldots10^{-2}$" is vaguer than needed — use $\mu_0 \approx 1{,}3\cdot10^{-6}$, which gives $5\cdot10^{-3}\,\text{T}$.

## Checked
- L2-05: the slope is $k$ throughout the task and solution, as in the brief; no slope symbol $A$ is left. The $A$ in L3-05 is the wire's cross-section.
- Recomputed L2-05 by least squares: $k = 2{,}512\,\text{mT/A}$, $\mu_0 = 1{,}256\,\mu\text{Vs/(Am)}$; 2,51, 1,26 and the ±4 % range agree.
- New L1-09: $5{,}03\,\text{mT}$, so $10^{-2}\,\text{T}$; the distractors give $2{,}5\cdot10^{-6}$, $5{,}0\cdot10^{-5}$ and $0{,}50\,\text{T}$, as their feedback says. Exactly one option is correct; the range 4,0…6,0 mT holds.
- New L2-09: read slope 2,5 mT/A gives 497 turns; the exact fit gives 490, inside ±4 %. New L2-10: 60 µT at 2,0 cm gives 6,0 A. Both match the figure code.
- Rewritten Kaava steps (L1-08, L2-01…L2-05, L3-01…L3-05): every row follows from the one before. The packet's diff runs the rows together, but the file has proper aligned rows.
- Recomputed the numeric answers of all tasks whose solutions changed: all inside their tolerances.
- L2-05, L2-06 and L3-04 still say in the task text that the data are example data, so the shorter captions mislead nobody.
- The 60° and 90° notation and the paragraph splits change no physics.
- answers.py runs and its asserts pass. Hash identical at the start and the end.
