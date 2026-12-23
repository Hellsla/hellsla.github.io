VERDICT: FAIL
CONTENT-HASH: d935aeb573207e70

## Blocking
- [Major] inquiry.json experiments koe-1, koe-2, koe-3, "Initial state" box — it reads "slits = hila": the raw Finnish option value on the English page — an English reader cannot understand the setting, and the control itself says "grating" — add `"values": {"raot": {"hila": "grating"}}` to each of the three experiments (or `values` under `sims.fy7-13` in lang/en.json) and check the box again.

## Polish
- [Minor] inquiry.json howto — "The graph shows the intensity" though the grating has no graph, and $b$ and $d$ are not mentioned — "With the double slit or the single slit you can set the slit width $b$ (and, for two slits, the separation $d$), and a graph shows the intensity of the light on the screen."
- [Minor] Initial state — "screen distance L = 1 m" differs from "1.00 m" in the task and on the canvas — two decimals if the formatter allows.
- [Minor] sim.js at 1280 px — the Slits select sits below the sliders it switches — keep it first, as at 390 px.

## Checked
- No packet captures existed; own captures of existing preview/en (scratchpad, no rebuild).
- Simulation grating, double slit, single slit at 390 px (double and single slit opened); experiment 1 after Set up at 390 and 1280 px; simulation with Käyttöohje, assumptions and calculation boxes open at 1280 px.
- No page errors, KaTeX errors or horizontal overflow. Theory, figures and exercises not reopened.

## Scores
illustrations 4 · typography 4 · Finnish 3 (English text) · accessibility 4
