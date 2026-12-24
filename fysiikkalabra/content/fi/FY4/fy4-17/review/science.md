VERDICT: PASS
CONTENT-HASH: 55daa0f123798dc6

## Blocking

## Polish

## Checked
- Mode: delta. The packet does not print the inquiry.json and lesson.md changes, so they were read with git diff: `siirto`, `check-2` and the figure `ydin`. The rest of the lesson was not reviewed again.
- `siirto` recomputed: 1000 kg/m³ · 0.300 m³ − 18.0 kg = 282 kg; buoyancy and total weight 2943 N each, as in the diagram.
- The mistakes 300 kg and 18 kg are outside the 2 % tolerance (276.4–287.6 kg), and their feedback is right.
- `check-2` recomputed: 0.320 kg / 1000 kg/m³ = 3.20·10⁻⁴ m³ = 320 cm³; the conversion 1 m³ = 10⁶ cm³ is right.
- `check-2` mistakes: 500 cm³ (whole cube), 180 cm³ (part above the surface) and 0.32 (value in dm³) are right, and so is 1 dm³ = 1000 cm³.
- Both diagrams rendered: weight from the centre, equal buoyancy up to the bottom surface, no acceleration.
- `ydin`: the aluminium body is now 36/50 of the wood's side, V = 0.373 of the wood; its buoyancy 37 and weight 101 fit the drawn 37 and 100 on the same scale as the wood (60 and 100).
- `ydin`: the floating block is 60 % submerged, as 600 kg/m³ requires; the description says the aluminium body is smaller.
- lesson-answers.py computes the same values; no old 12.0 kg or 288 kg is left.
- Hash the same at the start and the end.
