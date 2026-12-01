VERDICT: PASS
CONTENT-HASH: ffa061c1a007bddf

## Blocking

## Polish
- inquiry.json:aineisto — the task sits in Tutki, before the Kaava section, and asks the student to see that the slope is h/e; only hint 1 says so. Prior knowledge (eV, E = hf) and the model answer of johtopäätös make it reachable, but add one line to the task text: "Selvitä ensin, mikä suure kuvaajan kulmakerroin on" (a question, not the answer).
- inquiry.json:koe-1/koe-2/aineisto — the goal "spektrejä vertaileva mittaus laserdiodilla" is met only by text, a figure and exit-ticket item 2. No student action on spectra. A short optional compare-the-spectra item would fit, or leave it as it is for one lesson's workload.
- inquiry.json:ennuste-1 — the prompt gives no hint about what a student can argue from (the hook states the idea, the prompt does not). Add "Perustele energian avulla" if `justify` does not already show it.
- inquiry.json:koe-2 — nine readings plus a GA fit plus six-LED fit is a full hour with the exercises; mark the 1,70 and 1,80 V readings optional if the time is short.
- lesson.md Esimerkki — "Ero on pieni, kun ... tunnetaan vain muutaman prosentin tarkkuudella" sits in the Järkevyys stage as a justification of -1,7 %; say "Ero on muutaman prosentin" so the stage does not suggest the error is explained by data precision alone.

## Checked
- Path: hook → retrieval (optional) → two predictions that each experiment can refute (koe-1 locks U, varies LED; koe-2 locks LED, varies U) → sim → conclusion `explain` after both → data task → theory → example → exercises. The opening question is answered in the conclusion and the reflection.
- Wrong options each have feedback that names the misconception (Ohm's law, "bluer with voltage", "current stays constant"); feedback is gated on commitment.
- Simulation (390 and 1280 px captures): circuit, I-U graph that keeps the student's points, readouts and three closed boxes; makes sense when moved; the model values are called model values.
- Figure `ryhma` (tarkistus-2): legible at 360 px, slope not given, grid lines allow reading; description gives the same data without the answer.
- Staged example, seven stages, one step each, symbols before numbers; no paragraph over about 120 words.
- Exit ticket: item 1 tests the core idea (U_k from λ), item 2 the line width and uncertainty.
- Finnish: terms from the glossary, case after units correct; no corrections needed.
- Method: full; hash matched at start and end.
