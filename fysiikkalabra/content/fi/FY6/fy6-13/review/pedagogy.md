VERDICT: PASS
CONTENT-HASH: 064757156ef45165

## Blocking
None.

## Polish
- The graphics-only restyle keeps what the lesson depends on. I compared the before/after composite (docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-13-ennen-jalkeen.png) at 360, 390 and 1280 px for air, glass 4.0 mm / 400 cm² and the breakdown case (air 1.0 mm, 4.0 kV). In both versions the +Q/-Q charges, the green field arrows, the E, d and U0 labels, the Q-U line with the orange area W, and the red "läpilyönti" label with the spark are all there. The after version is slightly softer and lower in contrast, and the plot has a faint shadow. Nothing a student needs was lost. This is a check of the restyle only: I compared the images and did not run the simulation, which this round's brief does not ask for.
- The polarised dielectric molecules and the blue-tinted dielectric are visible in the glass case, so the lesson's "eriste polarisoituu" text still has its picture. In the breakdown case the spark is a bit paler than before but still unmistakable, and the text label backs it up, so colour is not the only cue.
- Optional: the faint line-and-shadow edge at the top right of the 1280 px captures looks like a rendering seam. It is cosmetic only.

## Checked
- Learning path against the slot's goals: the capacitor, dielectric effects (U, Q, W), the qualitative charge/discharge curves and breakdown strength are all covered. Capacitor connections are not taught, as required.
- Predictions 1 and 2 can be refuted by experiments 1 and 3. Variables are locked, the minimum number of records is set before the reveal, and each option's feedback repairs its own misconception.
- The simulation's text sits behind its named boxes (howto, model, calc). Its simplifications are stated: the model charges instantly, ignores edge effects, and the numbers are model values.
- The worked example is staged and ends with a sanity check that answers the opening question.
- The deterministic checks (layout at 360, 390, 768 and 1280 px, inquiry 195/0) passed before this review.
- The exercises were reviewed earlier (PASS) and are not part of this round.
- I read the packet through experiment 5. I did not read the rest of the inquiry, since this round changes only the simulation's drawing code.
