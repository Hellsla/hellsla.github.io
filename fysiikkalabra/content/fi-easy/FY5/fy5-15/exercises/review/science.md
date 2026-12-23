VERDICT: PASS
CONTENT-HASH: 7ed3a78490cf3bfd

## Blocking

## Polish
- exercises.json:399 (L2-10, third reason) — "muuttaa tuloksen yli kymmenkertaisesti" — the Finnish version has "muuttaa tulosta yli kymmenkertaisesti"; use the same form.
- solutions.md (L2-10, Muunnos) — "Ei tarvita: teho on watteina", but the task gives 1,0 mW and the conversion is made in Oletukset — say that the milliwatts were converted to watts above.

## Checked
- Delta, round 1: only the task text of L2-10 changed (the rule for suuruusluokka). Judged with its options, reasons, solution and answers.py lines.
- Recomputed: I = 7,96·10⁻⁷ W/m² at 10 m, 5,53·10⁻⁷ at 12 m, 1,24·10⁻⁶ at 8 m; level 59,0 dB.
- The new rule (coefficient over 3: next larger power) gives 10⁻⁶ at 8, 10 and 12 m, so the answer does not depend on the "noin".
- The rule agrees with the correct option's feedback and the solution ("Kerroin on yli 3"), and with the asserts in answers.py.
- Exactly one option is right under the rule. Distractors: 7,96·10⁻¹¹ (distance in cm) gives 10⁻¹⁰; P/r² gives 10⁻⁵; the power itself gives 10⁻³.
- The rule does not give the answer away: the student still has to find the coefficient.
- Hash the same at the start and the end.
