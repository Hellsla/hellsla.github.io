VERDICT: PASS

Science review, round 2, Lesson 6 · Mission Design (`jaksot/transatlantic/lessons/lesson-06.json`).

## Major

None.

## Minor

- **fig-flow** (alt text): the alt says "A row of five boxes", but the round-2 figure has a vertical layout. This is not a physics issue; the visual reviewer should confirm the wording.
- **hyp-2** (carried from round 1, C): $P=kA\,\Delta T/d$ is the steady-state law and is used here only qualitatively. This is a level-appropriate simplification and not a finding.

## Round-1 findings, rechecked

- **sol-ex4 Check:** the text now reads "two fewer thickness settings cut the time to a third". Going from three thicknesses to one is two fewer settings and a third of the runs ($36\to12$, $90\to30\,\text{min}$). The wording is now correct.
- **sol-ex3 (c):** the text now says "if the rover brakes the same way at both speeds", which states the condition. With the same braking, the braking distance grows with speed ($\propto v^2$), so "at least $3.0\,\text{cm}$" in (b) and the falsifier in (c) are correct.
- **sol-ex5:** there is one dependent variable (the faults found, out of $10$). The independent variable is the threshold ($3$ settings), and the data set and injected faults are controlled. False alarms are mentioned correctly as a later extension. The pass criterion is set before the test.

## Checked

I recomputed every number in one script from the task text:
- **scope-2, example-good, example-big:** $9$ runs, $3$ rounds, $39\,\text{min}$. $120$ runs, $40$ rounds, $520\,\text{min}$.
- **ex3:** $0.030\,\text{m}$ and $0.060\,\text{m}$ from $s=vt$, solved symbolically first.
- **ex4:** $36$ runs, $9$ rounds, $90\,\text{min}$. The cut gives $12$ runs, $3$ rounds, $30\,\text{min}$.
- **ex6:** mean $6.8\,\text{K}$, range $0.6\,\text{K}$, difference $2.6\,\text{K}$. The ratio is $4.3$, so "more than four times" is right.
- **Exit check 3:** $30\,\text{min}$.

Figure check: both redrawn figures (`kuvat/l06-variables.svg`, `kuvat/l06-problem-to-plan.svg`) have labels that match the captions, the text and example-good part 7. The controlled variables are start temperature, volume, lid and thickness. Neither figure claims a scale.

Consistency check: the variable definitions agree across the vocabulary, fig-vars, ex1, ex5 and exit check 1. The $55\,\text{min}$ limit, the run-count formula, the safety limits ($50\,{}^\circ\text{C}$, $5\,\text{V}$) and the 8-part proposal are the same in theory, examples, scope-check, criteria and solutions. The exercise 2 classification is correct. There is no simulation or hardware experiment.
