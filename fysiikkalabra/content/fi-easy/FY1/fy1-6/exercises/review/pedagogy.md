VERDICT: PASS
CONTENT-HASH: 14f5146eee0f8646

## Blocking
- none

## Polish
- solutions.md, fy1-6-L3-01 Sijoitus: Kaava simplifies to $\Delta v = g\,(t_1 - t_2)$, but Sijoitus computes $v_1$ and $v_2$ separately. Substitute into the last form: $\Delta v = 9{,}81\,\text{m/s}^2 \cdot (2{,}0\,\text{s} - 1{,}5\,\text{s}) = 4{,}905\,\text{m/s}$.
- solutions.md, fy1-6-L3-01: the lesson uses $\Delta v$ for a change of one body's speed over time; here it is the difference between two balls. Say so in Kysytty: "Tässä $\Delta v$ on kahden pallon nopeuksien ero."
- solutions.md, fy1-6-L1-09 Järkevyys: "Siksi $2{,}5$ sekunnissa se on noin $4\,\text{m/s}$" reads loosely. Use "Siksi nopeus on $2{,}5\,\text{s}$:n kuluttua noin $4\,\text{m/s}$."
- exercises.json, fy1-6-L1-09: with a table lookup and solving for $t$, the task is now closer to level 2 (rearrangement). Level 1 still has enough tasks without it.

## Checked
- L1-09 asks for the time instead of the speed: does not repeat the worked example; symbols solved before numbers.
- L1-09: $4{,}0 / 1{,}622 = 2{,}466$; two figures and the tolerance are explained.
- L3-01: the delayed release makes it a real reasoning task (own fall times, constant difference); the mass distractor remains.
- L3-01: $4{,}905\,\text{m/s}$ follows; the second question is answered and justified in Vastaus and Järkevyys.
- Both texts: situation first, question at the end; Finnish is correct.
- `answers.py` diff matches both new answers.
- 1280 px captures of 6-9 and 6-19: nothing clipped in the parts opened.
