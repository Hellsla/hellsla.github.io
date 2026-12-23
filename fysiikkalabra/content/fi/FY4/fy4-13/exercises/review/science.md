VERDICT: FAIL
CONTENT-HASH: cf4579923ec125d6

## Blocking
- **A** exercises/solutions.md:342 and 348 (L3-04) — the equal coupling forces are explained by the third law ("Kolmannen lain mukaan vaunu 2 vetää vaunua 1…", "yhtä pitkät … (kolmas laki)"), while the same solution lets the coupling pull the wagons. Coupling → wagon 1 and coupling → wagon 2 belong to two interactions, so they are not a third-law pair. This is the misconception the lesson's "Yleinen virhekäsitys" corrects for T₁ and T₂. They are equal because the coupling is light, as the task states — line 342: "Kytkin on kevyt, joten se vetää vaunua 1 taaksepäin yhtä suurella voimalla."; line 348: "(kytkimet ovat kevyet)". No number changes.

## Polish
- solutions.md:187–199 (L3-01) — F_akseli is defined as the rope's force on the axle (down), but in the pulley's diagram and equation it is the axle's force on the pulley (up). The size 2T is right — say that the two are equal and opposite by the third law.
- exercises.json:337 and 346 (L3-02, L3-03) — the tasks do not say that air resistance is neglected, as most of the others do — add it.
- exercises.json:50 (L1-06) — the pulley is called light but not frictionless, while the feedback uses the same T on both bodies — add "kitkaton". The answer T < G₂ holds anyway.

## Checked
- Mode: full review. All 23 tasks, solutions, answers.py and figures.
- Every numeric answer recomputed from the task text with own formulas; all agree with the key within tolerance.
- L2-05: slope through the origin gives 9.77 m/s². L2-06: 3.41 N and 3.49 N. L3-05: 0.920, 0.930, 0.877, 0.907 kg, mean 0.909 kg; 1.67 m/s.
- L3-04 numbers: 0.50 m/s²; 15, 6.0 and 27 kN; reordered 21 kN > 20 kN.
- L2-08: T = 3.14 N in both experiments; one right option and one right reason.
- L2-09 and L3-06: 1.56 N, 1.21 kg; the mistake values match their feedback.
- Diagram data balance with ma in every solution; the crate picture's lengths agree with 881, 491, 330 and 294 N.
- Task figures give the data needed and not the answer.
- Hash the same at the start and the end.
