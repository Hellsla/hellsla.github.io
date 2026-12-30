VERDICT: FAIL
CONTENT-HASH: ffe5cbdbb3121a06

## Blocking
- inquiry.json:20 — A. "How can you state the **strength** of a solution …" uses "strength" for concentration (Finnish: "väkevyyden"). The lesson's own Common misconception says "Concentrated and strong do not mean the same … Strength is a property of acids and bases", so the opening question teaches the confusion the theory corrects. — Fix: "How can you state how concentrated a solution is, so that it can be understood without tasting it?"

## Polish
- inquiry.json:341 — "$5.0\,\%$ of the mass $500\,\text{g}$ of sugar is needed" can be read as 500 g of sugar; 500 g is the mass of the solution. — "The mass of sugar needed is 5.0 % of the mass of the solution, 500 g, that is 25 g" (numbers in LaTeX).
- figures.json:34 — the conversion map labels c "concentration", while the text and the aria-label call c "molar concentration". — "molar concentration", if it fits.
- inquiry.json:112, 164, 216 — "Press *Initial state*", but the English buttons are "Set the initial state" and "Set up" (lang/en.json:296, 298). — name the real button.

## Checked
- Every number in lesson.md, inquiry.json and exit-ticket.json matches the Finnish text (number-by-number comparison).
- Recomputed: 5.0 %; 0.684 mol/l; 10.0 and 18.2 %; 2.05, 0.821 and 0.411 mol/l; 5.4 g; 0.50 mol/l; 25 g + 475 g.
- Molar masses 58.44, 180.156 and 342.296 g/mol are unrounded, as the guardrails require.
- Theory: volume of solution, mass of the whole solution, ppm by mass and the worked example say what the Finnish says.
- Choices: exactly one correct option each; distractors wrong and feedback correct.
- Home and class experiments: safety, accident and waste sentences carry the same content as the Finnish, home/school difference and "do not collect the pieces" included. Approval of safety texts is the teacher's; this report judges only their correctness.
- Figure labels and aria-labels compared with the Finnish; simulation opened in the mass view (1280 px) and in Experiment 2 (390 px): values and labels correct.
- Exit ticket: the volume ends slightly over a litre, so c is slightly below 1.0 mol/l; correct.
