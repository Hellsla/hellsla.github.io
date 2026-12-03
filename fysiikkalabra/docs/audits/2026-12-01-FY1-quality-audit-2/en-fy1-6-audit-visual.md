# Visual audit: fy1-6 (en), lesson. Hash c0491df37fb81267 (unchanged at end)

## Findings
No Critical, no Major.

- [Minor] lesson.md, vt-graph figure (fig-5-390) — the label reads `g = \dfrac{19.6\,\text{m/s}}{2.0\,\text{s}} = 9.81\,\text{m/s}^2`, but 19.6 : 2.0 = 9.8; the result carries three figures from a two-figure quotient (the worked solution of exp-1 writes 9.8). Fix: write `9.8\,\text{m/s}^2` or `\approx 9.81`.
- [Minor] free-fall figure (fig-3-390, fig-row-1280) — the label `t = 0\,\text{s}` sits against the holder at the top and nearly touches it. Fix: move the label 8–10 px left.
- [Minor] same-fall figure (fig-4-390) — the rows 0, 1, 2 s are unevenly spaced (the 1 to 2 s gap is much larger than 0 to 1 s) although the figure is not described as to scale; it can read as a distance relation. Fix: say "schematic, not to scale" in the aria-label or space the rows evenly.
- [Minor] lesson.md, Formula section — "velocity" and "speed" alternate within a paragraph (Δv named change in velocity, v called downward speed). Fix: use "speed" for $v$ and "velocity" only where direction matters, or one sentence stating that the motion is one-dimensional.
- [Minor] lab-1280 — the Initial state box prints "air resistance = 0 (no air: vacuum)" and "mass m_A = 1 kg" with other digits than the text ("1.0 kg"); generated from inquiry.json, so a shared-component matter.

## Evidence of strengths
Hero (Moon, astronaut, feather and hammer) is restrained, subject in the middle third, legible at 390 px. Free-fall figure is to scale with the correct blue velocity arrows and a bracketed distance column. The (t, v) graph has axes with units, honest scale, points distinct from the line, and the triangle shows Δt and Δv. Worked example stages render cleanly, chains aligned at `=` on a phone. Simulation controls are readable at 390 px. English is fluent, glossary terms (acceleration of free fall, acceleration) are consistent, with no mechanical phrasing. Number and unit are LaTeX throughout (none in plain text seen).

## Checked
Opened: fig-1, fig-3, fig-4, fig-5 at 390; sim-390; example-390-1; lab-1280; theory-1280-1. Not opened at full size: the Predict, Test and assess and exit ticket captures (triaged by contact sheet not read), the other 390 stage captures.

## Scores
illustrations 4 · typography 4 · Finnish (English) 4 · accessibility 4
