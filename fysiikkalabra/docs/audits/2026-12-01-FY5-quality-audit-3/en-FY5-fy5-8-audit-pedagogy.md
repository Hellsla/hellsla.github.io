VERDICT: PASS
CONTENT-HASH: 9bf85ca201cc7216

(Hash from `reviews.py hash fy5-8 --lang en`, at start and end. Without `--lang en` the command prints b2a62e4c8445f2f5; the packet and this report use the English hash.)

## Blocking
(none) — no Critical findings.

## Findings
- [Major] exp-1 / exp-2 (inquiry.json) — the simulation only evaluates F = -kx, F_k = kx and E_p = ½kx². The experiments confirm the formula the student has just been told about in the options' feedback. They cannot refute prediction 1 or 2, because the model fixes the sign and the proportionality. The lesson does call the numbers "model values", and the spring constants are hidden. Still, the evidence is the program's arithmetic, not the physics, and no real measurement set gets fitted except the made-up table in "mittaus". Fix: add a data-handling step to exp-1, such as a noisy set of readings where the student judges whether the points are proportional, or have the student find k of the hidden spring C from the graph.
- [Minor] pred-2 — the prompt gives 5 cm → 2.5 N and asks about 10 cm. It checks proportionality, but the "3.5 N" distractor is arbitrary and no real misconception behind it is named in its feedback. Weaker than pred-1 and pred-3.
- [Minor] hook vs. content — the opening title question (why the ball goes faster the further the spring is compressed) is only answered quantitatively in "siirto" (v = x√(k/m)). The Key idea and Summary never state v ∝ x. One closing sentence in the reflect prompt or the Summary would close the loop.
- [Minor] notation load — F, F_k, F_v and G appear within one page, with the subscripts explained only in a parenthetical in the sim's `calc` box. A student who skips the sim box meets F_k in feedback texts without a definition.
- [Minor] worked example step 3 — "The equation of motion is read from the free-body diagram: F − mg = 0" describes a body at rest. Use "condition for equilibrium" (same finding as the visual audit).
- [Minor] formula label "potential energy of a harmonic oscillator" — the formula is the spring's elastic potential energy. The glossary term and the lesson's other uses say "elastic potential energy".
- [Minor] link text "(page in Finnish)" to the laboratory page — honest, but an English student reaches a page they may not be able to use. Add an English page or mark it as optional.

## Checked
- Path follows the slot: direction of F, F = -kx, k from a gradient, E_p = ½kx². Prerequisites (fy5-7, Newton 3, FY4 energy, line fitting) are listed and recapped.
- Stage order is Pohdinta → Ennusta → Tutki → Teoriatiivistelmä → Sovella → Tarkista, with three predictions, a locked-parameter design and a conclusion `after` the experiments. Option feedback repairs the misconception.
- Worked example: six staged steps with the free-body diagram first. The numbers check (k = 392.4 N/m, E_p = 0.177 J, the triangle check).
- Transfer task: the pinball launcher task answers (3.354 m/s) and its mistake values (4.743, 0.1061, 335.4) check out. Mistake feedback is specific.
- Check-1 distractors are real misconceptions (minus sign as always negative, k negative). Check-2 tests sign and magnitude. Check-3 is a drawing task with observable criteria.
- Exit ticket tests the core ideas (k as gradient, symmetry of E_p, third-law pair). The model answers are correct.
- Not judged: exercises.json and solutions, which are not in this packet.

## Scores
2 Conceptual clarity 5 · 3 Pedagogical effectiveness 4 · 4 Exercise quality and variety 4 (only the in-inquiry tasks, checks and exit ticket seen; the exercise set is not in the packet) · 5 YO readiness 4 · 6 Experimental reasoning 3 (data given and read, but the sim's evidence cannot refute; uncertainty only mentioned in the text; the one real fit is the made-up table) · 10 Phone usability of tasks 4
