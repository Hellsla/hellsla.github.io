VERDICT: PASS
CONTENT-HASH: 8284ef22e9fb338d

## Blocking

## Polish
- [Minor] sim chart (sim-390, sim-1280) — the label "T 24,6 °C" wraps to two lines at the right edge — keep it on one row if there is room.
- [Minor] Tutki "Alkutila" (exp-koe-1-390, exp-koe-2-390; untouched text) — "20 °C", "80 °C" and "800 J/(kg·K)" are plain text beside KaTeX quantities — set each whole quantity as inline maths.
- [Minor] koe 2 (exp-koe-2-390; untouched) — the text says "kylmän/kuuman veden massa", the sliders say "Veden massa" and "Kappaleen massa", and the hot water is drawn as a red block — add a short line saying that "kappale" here means the hot water.

## Checked
- Delta: the only code change is how the "Upota" button is bound; the test assertions also changed (not a visual matter).
- contact-1 (captures #1–#12, for layout survival).
- sim-390, sim-t25-390, sim-t50-390, sim-t100-390, sim-1280, sim-t50-1280.
- exp-koe-1-390-1, exp-koe-2-390-1, lab-1280-1.
- "Upota" starts the run at both widths; curves, readout, labels and controls are legible and nothing is clipped.

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
