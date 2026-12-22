VERDICT: FAIL
CONTENT-HASH: d0cdddefa5e06a54

## Blocking
- inquiry.json:376 (`siirto`) — the new transfer task has no `mistakes`, so a typical wrong answer (missing ln 2, ratio taken as the number of half-lives, linear decay) gets no repairing feedback; CLAUDE.md "Lesson form" 5 and docs/inquiry.md require it for the transfer task. Fix: current: no `mistakes` key; add after `hints`:
  `"mistakes": [{"value": 10.8, "feedback": "You calculated $T_{1/2}\\ln(A_0/A)$. Divide by $\\ln 2$ as well: that gives the number of half-lives that the ratio $6.00$ corresponds to."}, {"value": 36.1, "feedback": "The ratio $A_0/A = 6.00$ is not the number of half-lives. Each half-life halves the activity, so the number $n$ satisfies $2^n = 6.00$."}, {"value": 10.0, "feedback": "You assumed that the activity decreases steadily. In each half-life half of what is *left* disappears, not half of the original."}]` (escape backslashes as in the file).

## Polish
- inquiry.json siirto, hint 3 — ‘order of magnitude’ is the wrong term for bounding. Current: ‘Check the order of magnitude: $4 < 6 < 8$, so …’. Proposed: ‘Make a rough estimate first: $4 < 6 < 8$, so …’.
- lesson.md:162 — Current: ‘How soon is the activity $100\,\text{MBq}$?’ Proposed: ‘How long does it take for the activity to fall to $100\,\text{MBq}$?’
- lesson.md symbols paragraph — $N$ has no unit that would tell the meanings apart. Current: ‘The unit tells which is meant:’. Proposed: ‘For $A$ and $\lambda$ the unit tells which is meant:’.

## Checked
- Path and opening question: predictions, three controlled experiments that can refute them, conclusion, theory; the question is answered.
- New symbols, e and N-from-mass paragraphs follow their formulas and are followable; page form unchanged, no new figure needed.
- Decay-law figure without the 3/4 mark is legible; its description matches.
- Iodine stop box prepares the time calculation; answer hidden until opened.
- siirto: situation first, question last, three progressive hints, complete solution (15,5 h checked).
- Criteria edits are observable and match the questions; Etsi virhe now in the core path.
- Phone and 1280 px captures: nothing clipped; hash unchanged at end.
