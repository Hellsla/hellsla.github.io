VERDICT: PASS
CONTENT-HASH: a7223b85e5df2a79

## Blocking
(none)

## Polish
- [Minor] sovella s10 c, model answer — the display that extends the line to 8 s starts with the bare value `15.0 m/s`; the quantity (`v`) is only in the sentence before it — optional: start the first row with `v =`.
- [Minor] Work from an area, Reasonableness — "the work 0.54 J over the whole 0–12 cm" breaks the line between "0" and "–12 cm" at 390 px — optional: non-breaking join.
- [Minor] fig s8-kuvaaja, linearisointi, anatomia, s3-sovitus — unchanged since round 5 (circled read point beside a data point; small type at 390 px; tight legend/label).

## Checked
- Round 7, delta. `git diff HEAD -- content/en/units/fy9-mittaaminen` touches unit.md (one line) and review/pedagogy.md (report only). The unit line: Taitopolku tangent example, Substitution, unit `\text{m/s}` is now `\dfrac{\text{m}}{\text{s}}`. Value, numbers and the Answer line unchanged. Shots stamp matches hash a7223b85e5df2a79.
- Opened capture stage-selita-1280-6 (1280 px): Substitution row is one line, `v = (2.00 m - 0.00 m)/(3.0 s - 1.0 s) = 1.0 m/s` with the unit stacked at the same size as the main fraction; baseline and = aligned, nothing clipped, reads well and matches the Finnish source.
- Opened capture stage-selita-390-7 (390 px): the label "Substitution:" is on its own line and the chain wraps below it, as the layout rules do for long chains; the stacked unit sits right after 1.0, aligned with the fraction bar, inside the card, no horizontal overflow. The Answer line still gives `1.0 m/s` inline: consistent.
- Not re-opened: all other captures, since nothing else changed since the round 6 PASS (63bbcdac556a018a).

## Scores
illustrations 4 · typography 5 · Finnish 4 (English judged) · accessibility 4
