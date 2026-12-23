VERDICT: PASS
CONTENT-HASH: b21d1c5184fc4986

## Blocking

## Polish
- exercises/solutions.md:129 (L1-07) — The Mallivastaus puts the correct option in quotation marks as "…heilahdusajan pituuteen?", but the option and `answer` say "…heilahdusaikaan?". The meaning is the same, but the quote is not exact. — Fix: quote the option as it stands.
- lessons/FY1/fy1-8/figures.py:251 (fy1-8/two-balls-ramp) — Still open from the previous report: the description names the materials of the balls but not their different sizes. — Fix: add a size word.

## Checked
- The diff has three changes: two lengthened distractors in L1-07, the same two quotes in its Mallivastaus, and moved math delimiters in the Annettu line of L2-07.
- L1-07 "Millainen heiluri on ja mistä osista se on tehty?": still wrong. It names no variable to change and none to measure; it asks for a description. Its feedback fits the longer text.
- L1-07 "Miksi heiluri ylipäätään heiluu edestakaisin?": still wrong. It asks for an explanation and names no variables, and its feedback fits. The added word makes no false physics claim.
- L1-07 has exactly one correct option (string length and period), which matches `answer`. The two new distractor texts are quoted exactly in the solution.
- L2-07: the five $(t; s)$ points are unchanged and only the equals sign moved inside the math. My least-squares slope is 0,2995 m/s and 1/3,3 = 0,303 m/s; both agree with the answer 0,30 m/s.
- The old option texts are no longer in exercises.json or solutions.md.
- The hash was b21d1c5184fc4986 at the start and at the end.
