# PR 2.5a (71.1): lesson 2 "Living Beyond Earth", work half

Page: `jaksot/transatlantic/jakso.json`, page `transatlantic-lesson-2.html`, after "Choose a question": work activities (40 min), predict, fair test, equipment, safety (warm water only, never boiling), procedure, table of readings, graph, Figure 5 (`kuvat/cooling-curves.svg`, original), reading questions, claim, optional sources of error, habitat engineering challenge with criteria, Mission Log wrap-up entry (text only; the Mission Log tool is PR 2.6), check questions, six exercises (levels 1-2) with example data.

Split (coordinator 2026-12-09): the simulation is **not** here. `scripts/jaksot.py` has no interactive block (spec in `sim-spec-thermal-insulation.md`; shared PR 2.5s adds `simulaatio` and a closed-box `avattava`, then 2.5b builds the simulation). Model answers are complete (given/asked, principle, symbols, units, substitution, answer, check) but kept as a draft here (`model-answers-draft.md`, `answers-draft.json`), not on a public page, until `avattava` is on main; then they move behind "Näytä ratkaisu"-style boxes in the page. Until then the page says "check your answers with your teacher".

## Gate (reviewer agents by hand from `packet.md`)
| Review | Round 1 | Round 2 |
|---|---|---|
| Science | FAIL (M: k/thickness claim) `science-review-round1.md` | PASS `science-review.md` |
| Pedagogy | FAIL (3 Majors: workload, fair test, premature k reason) `pedagogy-review-round1.md` | PASS `pedagogy-review.md` |
| Visual and editorial | FAIL (a-ex3 Celsius written as kelvin) `visual-editorial-review-round1.md` | PASS `visual-editorial-review.md` |

After round 2 only wording polish (wrap-up heading, "change the wrapping", "no heat-power calculation yet").

Deterministic: `check_layout.py transatlantic-lesson-2` OK at 360, 390, 640, 768, 1024, 1280, 1440, 1920 px (en, fi-easy, default); `test_jaksot.py` passes. Screenshots at 360 and 1280 px: `lesson-2-*.png`, `s-*-*.png`.

## Chang'e-4 radiation value (1.4 mSv/day)
Not confirmed, so "indicative only" stays. The original paper (Zhang and others, Science Advances 2020, doi 10.1126/sciadv.aaz1950) could not be read. After the coordinator allowed pmc.ncbi.nlm.nih.gov and europepmc.org (2026-12-09): PMC answered a plain request with a reCAPTCHA challenge page and the Europe PMC REST endpoint with HTTP 403 (a bot refusal, not a network block); www.science.org and DLR are still blocked. Getting past a site's refusal of automated clients is not done here. What is missing: the paper's full text by a route that serves automated clients, for example the NCBI E-utilities or PMC OA service (eutils.ncbi.nlm.nih.gov, www.ncbi.nlm.nih.gov/pmc/utils/oa) or a copy the teacher downloads into the repository. The queue reminder stays.

## Left on purpose
- The readings table has no cell borders at 1280 px and stacks at 360 px (shared `taulukko` component; a shared PR).
- If the habitat figure (71.2b, #1207) is merged first, figure numbers on the page may need renumbering (Figure 5 is the new one).
- Step 4 of the work part (10 min) is tight; optional parts are marked.
