# Science review, round 2: TSC Lesson 14 · Science Fiction 2040 (71.10n)

VERDICT: FAIL

Source `jaksot/transatlantic/lessons/lesson-14.json` (commit 11407690): a script found every block string in the packet word for word. The only strings it did not find were the page lead and the stage names, which are not physics. Screenshots opened: **26 of 26** (`after-390-01…15`, `after-1280-01…11`). Every closed box and solution is open in them, and they match the source. The two SVGs' text labels match their alts.

## Round-1 findings
- ex2 / sol-ex2 (b), label-examples: **fixed**. "A sealed farm on the Moon that feeds a whole base" has not been built yet and only has to be scaled up, which fits the new definition.
- sol-ex5 Problem 1: **fixed**. "No pause" is now labelled fiction, and the answer gives the reason.
- sol-ex5 Problem 2: **fixed**. The live link is now established knowledge, and the two rewrites (plausible, fiction) are different tasks.
- delay-2 vs sol-ex3: **fixed**. Both say $5.00\cdot10^{2}\,\text{s}$.
- sol-ex4: **fixed**. It gives $1.5\cdot10^{3}\,\text{s}$ and $4.2\,\text{h}$.
- sol-ex3: **fixed**. It says "after about $17\,\text{min}$".
- fig-planner alt: **fixed**. It says "gains and losses" and includes the line about the order of the numbers.

## Major
- **sol-ex6, Label** (new, because the labels block now has a decision rule): the reason given is "technological possibility, because it is an engineering idea that no law of physics forbids". Under the lesson's own rule (labels, and sol-check 1: "no law forbids it, so it is not fiction, but we do not know how to build it, so it is not a technological possibility"), "no law forbids" is the test for speculation. It does not make something a technological possibility. A student who checks their answer against this model learns the wrong test. Fix: give the reason as "we know how to build farm robots (they exist), it only has to become cheaper; how cheap is open".

## Minor
- **labels**: the decision questions lead only to four of the five labels. "Model" is never reached, but Figure 2 and ex2 treat it as one of the five. Add one question, for example "Is it a tested simplification of something measured? Then it is a model."
- **vocabulary, row "speculation"**: "an idea with no test or evidence yet" is a different test from Figure 2's "no known way to build it yet". Under the vocabulary wording, the not-yet-built Moon farm in ex2 (b) could be called speculation. Give the vocabulary row the same meaning as Figure 2.

## Checked, correct
- **Delays, recomputed with my own script** ($c=299\,792\,458\,\text{m/s}$). All page values agree with these results:
  - Moon: $1.282\,\text{s}$ one way, $2.564\,\text{s}$ there and back.
  - Sun: $500.3\,\text{s}=8.34\,\text{min}$ one way, $16.68\,\text{min}$ there and back.
  - ex4: $1501\,\text{s}=25.0\,\text{min}$; $10t=4.17\,\text{h}$.
  - Exit question 2 (with $c=3.00\cdot10^{8}\,\text{m/s}$): $1.0\cdot10^{3}\,\text{s}=16.7\,\text{min}$.
- **Ratio check in ex4**: $4.5/1.5=3$ holds.
- **Calculations**: $t=s/c$ is solved symbolically first in every solution. The vacuum and mean-distance conditions are stated.
- **sol-ex5**: "breaks the known speed limit" is correct physics.
- **Labels**: sol-ex2 (c), fiction (mass cannot reach $c$), is correct. (d) as speculation and exit 1 as speculation follow the rule.
- **Example planner**: it is internally consistent.
- **Sources**: the MAFY values are unchanged and nothing invented is presented as measured.
