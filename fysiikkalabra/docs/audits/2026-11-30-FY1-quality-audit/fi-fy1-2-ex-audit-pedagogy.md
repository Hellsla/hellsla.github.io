AUDIT (pedagogy, full) fy1-2 exercise set. Hash at start and end: 763ab4659971eb79. No screenshots in the packet, so phone usability was not judged.

## Critical
none

## Major
1. **L1-03 repeats the lesson's own example.**
   Evidence: the task is "Pöydän pituus 1,85 m ja leveys 0,92 m ... pinta-ala"; lesson.md has "1,85 m · 0,92 m = 1,702 m² pyöristetään arvoon 1,7 m²". It is also a core task, so the answer is on the page.
   Fix: new numbers, for example 2,35 m and 0,80 m (the trailing zero adds a trap), or a floor-area context.
2. **L2-07's figure contradicts the task.**
   Evidence: the task asks how long it takes to fill a "12 l:n ämpärin"; the catalog description of `fy1-2/tap-bucket` says "Ämpäri on lattialla puoliksi täynnä vettä". A student may compute the remaining half (0,5 min).
   Fix: redraw the bucket empty or marked "12 l", or say "tyhjän ämpärin" in the task.
3. **Unit analysis is assumed and not taught (L1-08, L1-09, L2-07, L3-04).**
   Evidence: the brief and the lesson have no unit-analysis method. L3-04 needs the system "m^(a+b) s^(-2b) kg^c" solved for exponents.
   Fix: teach the method in the lesson (see the lesson report), or give L3-04 a hint ladder and move the exponent system to a worked step.
4. **L2-08 is a level-3 task in a level-2 slot, and its check covers the least important part.**
   Evidence: four parts a–d, two English BIPM pages, and only b) is checked (0,0001 %). The needed value (25 µg) comes from an external page, so a changed page breaks the task.
   Fix: quote the data in the task, keep the links as sources, move the task to level 3, and add a self-check for a), c) and d).
5. **Two level-3 tasks are plug-in.**
   Evidence: L3-01 "Kuinka monta astronomista yksikköä yksi valovuosi on?" gives every constant; the answer "valovuodessa on noin 63 000 AU" is already in ennuste-1's feedback. L3-02 is one ratio chain with all values given.
   Fix: give L3-01 a decision to make, for example whether 1 ly vs 4,2 ly to Proxima fits on a 1920 px screen at the sim scale. Give L3-02 a comparison to argue.

## Minor
- L1-02: the solution says "Loppunolliin päättyvänä kokonaislukuna annettu 384 400 km on ... tarkka arvo", but the lesson says trailing zeros of a measured value are ambiguous. Write the task value as `3,844·10^5 km`.
- L1-05 repeats the sim's `calc` example (Sun = 401 px). Change the body (Jupiter, 139 820 km).
- L1-07 (km/h to m/s, level 1) needs quotient-unit conversion that the lesson shows nowhere. Add an example to the lesson.
- L1-10 is lookup, unit conversion and division, which is two steps at level 1. Move it to level 2 or say "ilmoita matka metreinä".
- L2-04 repeats the siirto task's v·t with Voyager. Seven of 23 tasks are space contexts; vary them.
- L1-01 and L1-02 solutions assert "joten 1 µm = 10^-3 mm" from "10^-6 ja 10^-3". Add the step 10^-6 : 10^-3 = 10^-3.
- L2-07 and L3-05 ask for an explanation or justification, but only the number is checked. State the criterion in the solution as a self-check.

## Scores
- 2 Conceptual clarity (solutions): 4. All seven solution steps are present and follow the house rules; some prefix steps are asserted.
- 3 Pedagogical effectiveness: 3. Feedback names the misconception, but the L1-03 repeat and the figure mismatch cost points.
- 4 Exercise quality and variety: 3. The counts are fine (10/8/5) and the types are varied, but there are repeats, two plug-in L3 tasks and an untaught prerequisite.
- 5 YO readiness: 4. L3-03, L3-05 and L2-05 are exam-like; the L2-08 aineisto is mislevelled.
- 6 Experimental reasoning: 3. Tables are read and corrected (L2-06), but there is no uncertainty or Δx anywhere; L1-04 reads a ruler to the millimetre without stating the reading uncertainty.
