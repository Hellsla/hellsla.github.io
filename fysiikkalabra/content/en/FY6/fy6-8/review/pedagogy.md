VERDICT: PASS
CONTENT-HASH: 490c4befd9a404a9

## Blocking
None.

## Polish
- content/en/FY6/fy6-8/inquiry.json:332 (conclusion criteria) — "The answer says that the numbers are values of a model and not measurements." is not asked for in the prompt, which says "On the basis of your tables" — add "Also say what kind of numbers you used." or drop the criterion.
- content/en/FY6/fy6-8/inquiry.json:488 — "so for the same total current only half of the voltage that would be across the internal resistance of a single battery is left across each internal resistance, and ..." is very long — split: "For the same total current, each internal resistance then has only half the voltage that a single battery's would have. The internal resistance of the combination is $R_\text{s} : 2$."

## Checked
- Full delta packet read (inquiry and lesson diffs).
- "In the model, something different happens" feedbacks still name the evidence and repair the same misconception.
- "several volts" for the car battery drop reads correctly and supports the opening question.
- The summary's reversed-battery rule matches the series section of the theory (lesson.md line 200, grepped).
- "SI units" is correct.
- Capture opened: worked example at 390 px (part 1).
- Not opened: theory, Tutki and Tarkista captures; simulation not run; exercises not judged.
- The packet says check_lesson.py was not run for this language; I did not run it.
