VERDICT: FAIL
CONTENT-HASH: 838897559c881708

## Blocking
- content/fi/FY5/fy5-11/lesson.md:43 (figure koysi, free end, after) — the label moved to x=419 but the painted picture (assets/pics/fy5/fy5-11-koysi.webp) was not regenerated: the v now sits on the arrowhead and hides the direction of the reflected pulse — set that one label back to x=407, or keep x=419 with width=21; check the rendered figure.

## Polish
- content/fi/FY5/fy5-11/inquiry.json:44 — the option saying the result depends on wavelength cannot be tested while koe-1 locks λ — invite the student to repeat with another wavelength afterwards.
- content/fi/FY5/fy5-11/lesson.md:56 — the diffraction paragraph is well over 120 words — split before "Jos rako on monta aallonpituutta leveä".
- content/fi/FY5/fy5-11/inquiry.json:293 — a criterion expects the model's values although the prompt does not ask for them — ask for them in the prompt.
- simulation, rope setting — the λ, angle and slit sliders stay enabled though they do nothing — disable or hide them.

## Checked
- Delta: the diff of c8e480ef46 (two label positions in figure koysi; pulse position in figures.py).
- Rendered the figure from lesson.md (fi, en): the fixed-end label is clear; the free-end one covers the arrowhead.
- Text, inquiry, exercises of the lesson unchanged since the last PASS; previous polish carried over.
