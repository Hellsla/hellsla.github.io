# PR 2.5b (71.1): thermal-insulation simulation

Built: `assets/sims/transatlantic/thermal-insulation/` (`model.js`, `sim.js`), strings `sims.thermal-insulation` in the three lang files (English in all), `tests/models/thermal-insulation.test.js` (model against the closed form and a numeric integration, run by `scripts/test_models.py`) and `scripts/test_thermal_insulation.py` (strings; CI checks-1), `tests/sims/transatlantic-lesson-2.json` (browser assertions, run when the page embeds the sim). Not embedded on the lesson page yet: it waits for #1208. The `simulaatio` block to paste after `fig-heat` is `simulaatio-block.json` (id `sim-insulation`); also add to the page's Sources list the Engineering ToolBox thermal conductivity table (https://www.engineeringtoolbox.com/thermal-conductivity-d_429.html), which gives the indicative values (not re-fetched in this session).

Gate (reviewers by hand, packet `packet.md`):
| Review | Round 1 | Round 2 | Round 3 |
|---|---|---|---|
| Science | FAIL (no outer film, Moon -100 °C) | PASS | |
| Pedagogy | FAIL (unlabelled runs, times) | PASS | |
| Visual and editorial | FAIL (calc line clipped) | FAIL (legend at 360 px) | PASS |

Deterministic: `test_sims.py transatlantic-lesson-2` PASS (fi, en, fi-easy), `check_layout.py` OK at 360, 390, 640, 768, 1024, 1280, 1440, 1920 px (local embed). Screenshots `sim-running-*.png`, `sim-boxes-open-*.png` at 360 and 1280 px.

Left on purpose: controls sit under the pictures on a phone (shared site.css order); the canvas is 600 px wide on a wide card (shared component); the outer air film is not modelled (stated in the model box); conductivity values are indicative and unverified against the source in this session; aluminium was dropped; doubled arrowheads are cosmetic.
