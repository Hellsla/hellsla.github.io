VERDICT: FAIL
CONTENT-HASH: 8ca24ca52b4f3550

## Blocking

1. **A, causality/definition (unit.md, Key idea, new text).** "For fusion power to exceed the heating, the plasma must be hot, dense and held for long enough, and the helium nuclei must be able to replace the heat that leaks away." The last clause is the condition for **ignition**, not for $Q > 1$. At $Q = 1$ the helium nuclei give only $0.20\,P_\text{heating}$; even at $Q = 10$ they supply two thirds of the heating, not all of it. This contradicts check-1's feedback, which correctly says ignition is when the plasma heats itself. Fix: say that fusion power exceeds the heating once the plasma is hot, dense and confined long enough (enough $n\,T\,\tau_E$). Keep "the helium nuclei replace all the losses" for ignition or self-heating, or say that they take over a growing share of the heating.

2. **A, internal consistency/assessment (teacher.md, Assessment).** The bullet "The explanation task: 500 MW is heat in the plasma … ITER has no turbines … 110–620 MW … far more than the 50 MW" still describes the old `check-explain` task. The rewritten task (Q = 20, 100 MW, 40 % heating efficiency, one-third turbines) asks and is marked for something else: 2000 MW, about 670 MW, 250 MW, about 420 MW minus the plant's own use, and one more requirement. Rewrite the bullet to match the new criteria.

## Polish

- Key idea: the loss channels are listed twice ("escape across the field and radiates" / "conduction, turbulence … radiation"). This is not an error.
- "The energy confinement time is how long the plasma keeps its energy once the heating is off" is acceptable at this level (C). "Stored energy divided by loss power" would be more exact.
- Worked-example reasonableness, "$Q = 10$ is far above JET's $0.67$, which is why ITER is so much larger": the causality runs from size to $Q$. The new Key idea sentence says it correctly. This text is unchanged.

## Checked

Hash is 8ca24ca52b4f3550 at both start and end. I recomputed in one script:
- gain-alpha: $Q = 3.0$, $P_\alpha = 47.73\,\text{MW}$. The answer is 47.7 and a student's rounded 48 is 0.6 % off, inside the 3 % tolerance. Mistake values check out: 15.9 (share × heating) and 192 (neutron share, 14.1/17.6 × 240). 47.7/80 = 60 % ✓. "Less than the heating at Q = 3" holds because $P_\alpha/P_\text{heating} = 0.2Q$. The two significant figures are justified by 3.5 MeV. Symbolic-first, seven steps ✓.
- check-explain: 2000 MW; 667 ≈ 670 MW; 250 MW; 417 ≈ 420 MW ✓. The criteria match the prompt and the model answer. Counting only the fusion heat at the turbines is the stated assumption (C).
- Worked example: Q = 10, 99.4 MW ✓; the momentum argument gives one fifth ✓.
- Tritium: N = 7.09·10²² ✓; 0.355 g ✓. Mistakes check out: 0.000888 g, 0.237 g, 355 ✓. 2814 pulses/kg ✓.
- JET: 16/24 = 0.67 ✓. Each check has exactly one correct option and its distractor feedback is right.
- Review prompt rewrite: "about four times lighter" is right.
- Bar chart is to scale (0.5075 px/MW): 50, 500, 100, 110 and 620 MW all lie within 0.5 px.
- Air/plasma density ratio of about 2.5·10⁵ ✓.
