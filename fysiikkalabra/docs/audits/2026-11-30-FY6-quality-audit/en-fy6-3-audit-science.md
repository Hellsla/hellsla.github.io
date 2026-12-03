VERDICT: FAIL
CONTENT-HASH: 7cbfe68258311b7d

## Blocking
- inquiry.json:75 (ennuste-1, option "The current stays the same…", feedback) — "In the lamp electrical energy is changed into light and heat, not current." The Finnish original says "valoksi ja hehkulangan sisäenergiaksi"; the translation reintroduces the energy-into-heat wording the guardrail (P1) forbids from FY3 on. A (translation error). **Major.** — Fix: "…is changed into light and internal energy of the filament, not current."

## Polish
- inquiry.json:477 (tarkistus-3 model, criterion 3; same in fi, fi-easy) — "must be small so that the conductor does not heat up dangerously": the heating per metre ($I^2\rho : A$) does not depend on the cord's length, so heating does not explain why a *long* cord needs thicker conductors; the voltage drop does. B, **Minor**. — Fix: name the voltage drop as the reason that grows with length; keep heating as a general reason for adequate thickness.
- lesson.md:53 — "In a long conductor an electron collides more often on its way": the collision rate is the same; the number of collisions grows. C/B, **Minor** (fi has the same "useammin"). — Fix: "collides more times on its way".
- inquiry.json:365 (virhe, correct feedback) — "Only on a straight characteristic curve do the tangent and the line drawn from the origin coincide": true only for a straight line through the origin. B, **Minor** (same in fi). — Fix: "on a straight characteristic curve through the origin".

## Checked
- Recomputed all numbers in one script: lamp 0.1817/0.250 A (×1.38), $U : I$ 8.26/12.0 Ω, tangent slope 26.7 Ω, worked example 4.8 m (2.5 Ω/m), transfer 0.408 Ω and both mistake values, check 2 best line through origin 22.0 Ω from the five figure points, exit ticket 150 Ω and ¼, koe-3/koe-4 resistances and currents, nichrome/copper 64.7: all agree with lesson-answers.py and the text.
- Figure *curves*: scale 1050 px/A, 71.5 px/V; resistor point (0.30 A; 3.0 V), lamp point (0.25 A; 3.0 V) and the lamp curve at 1.5 V (0.182 A) are to scale.
- Figure *measure-circuit*: ammeter in series, voltmeter across R, current arrows + → −.
- sim.js models equal the `calc` box and lesson-answers.py; simState gives `I` at every experiment's initial and locked values; each experiment locks what it must (comp; U and A or U and l).
- Ohm's law stated with its condition (constant temperature, metals) in theory, summary, glossary and checks; filament and diode named as exceptions.
- Every numeric number in inquiry.json and exit-ticket.json is identical to the Finnish original.
- Each choice item has exactly one correct option; distractor feedback right apart from the item above.

## Scores
- Dimension 1 (physics correctness): 4 — all numbers and models right; one guardrail break introduced in translation.
- Dimension 6 (internal consistency, physics): 4 — theory, sim boxes, feedback and summary agree; the en feedback contradicts the lesson's own "internal energy" wording.
- Findings: 0 Critical, 1 Major (A), 3 Minor (2 B, 1 C/B).
