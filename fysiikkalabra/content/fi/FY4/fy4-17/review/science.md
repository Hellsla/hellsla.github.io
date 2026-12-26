VERDICT: PASS
CONTENT-HASH: 59da7d6b212e8992

## Blocking

## Polish
- inquiry.json `siirto` — 282 kg assumes that the load itself displaces no water — say that the load stays above the surface.
- exit-ticket.json (Ilmapallo leijuu) — "pallon paino" should include the gas inside, as the theory says ("pallon ja heliumin paino yhteensä") — write "pallon ja sen sisällä olevan kaasun paino".
- lesson.md (Esimerkki, task text) — h = V_syrj/L² holds only when the cube floats with its bottom face horizontal — say so in the task.
- inquiry.json `simulaatio` `calc` — in F_noste + F_v − G = ma the F_v is signed (negative when the cube rises), but the readout shows its magnitude — add "F_v on negatiivinen, kun kuutio nousee".
- sim.js `diagram` (390 px, cube moving) — the label boxes of F_v and G overlap for moments of the run when both arrows end at about the same height; the settled and held diagrams are clear — move the F_v label further right.

## Checked
- Hash the same at the start and the end; since the last PASS only sim.js changed: phone panel height 520, body at y 265, len 195, room 200. Forces, motion, simState and the wide layout are untouched.
- Phone geometry: 200 units fit above and below the body, so no arrow is cut a second time by the panel edge.
- Sim run at 390 px, held: 5 materials × 3 liquids × 3 volumes × 4 depths (180 states); G, F_noste and F_p agree with my own formulas in all.
- Sim run at 390 px, released: 5 × 3 × 2 volumes (30 runs); all settle, and F_noste, N and the submerged share agree.
- Phone force diagrams seen for pine, aluminium and steel in water, pine and steel in mercury: directions, application points and break marks right, held and settled arrows add up, every label visible.
- Recomputed: worked example 0,640 and 6,40 cm, `siirto` 282 kg, `check-2` 320 cm³, `check-3` 2,65 / 0,981 / 1,67 N, person in air 0,89 N, iceberg 0,90, steel in mercury 57,6 %.
- Experiments 1–4: each setup isolates its varied parameter, and the quoted values are the sim's.
- Predictions, questions and checks: exactly one correct option, distractors wrong, feedback physics right.
- Theory, summary, model answers and exit ticket agree; the conditions for depth independence, F_noste = G and the release equation are stated.
