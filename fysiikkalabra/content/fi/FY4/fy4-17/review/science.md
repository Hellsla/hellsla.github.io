VERDICT: PASS
CONTENT-HASH: c0a96dcc358ff4c1

## Blocking

## Polish
- inquiry.json `siirto` — 282 kg assumes that the load itself displaces no water — say that the load stays above the surface.
- exit-ticket.json (Ilmapallo leijuu) — "pallon paino" should include the gas inside, as the theory says ("pallon ja heliumin paino yhteensä") — write "pallon ja sen sisällä olevan kaasun paino".
- lesson.md (Esimerkki, task text) — h = V_syrj/L² holds only when the cube floats with its bottom face horizontal — say so in the task.
- inquiry.json `simulaatio` `calc` — in F_noste + F_v − G = ma the F_v is signed (negative when the cube rises), but the readout shows its magnitude — add "F_v on negatiivinen, kun kuutio nousee".

## Checked
- Hash the same at the start and the end; since the last PASS only the x position of the upward F_v arrow (sim.js) and the simulation lead sentence changed; the new lead is true in both layouts.
- F_v while sinking: still pushes up on the bottom face, opposite to the velocity; it uses the place of N, but the code never draws both (v = 0 on the bottom).
- Diagrams of a sinking cube seen at 390 and 1280 px (pine, ice, aluminium, steel in water; steel in mercury): directions, application points, names and break marks right; G, F_noste and F_v clearly apart.
- 20 released runs (10 set-ups at both widths), sampled frame by frame: no two label boxes overlap (the previous F_v/G remark is fixed), F_v always opposes v, and the net force equals ma.
- The same runs settle at my own values of F_noste, N and the submerged share.
- Held cube: 180 states at each width (5 materials, 3 liquids, 3 volumes, 4 depths); G, F_noste and F_p agree with my own formulas.
- Recomputed: worked example 0,640 and 6,40 cm, `siirto` 282 kg, `check-2` 320 cm³, `check-3` 2,65 / 0,981 / 1,67 N, person in air 0,89 N, iceberg 0,90, steel in mercury 57,6 %.
- Experiments 1–4: each setup isolates its varied parameter, and the quoted values are the sim's.
- Predictions, questions and check-1 figures: exactly one correct option, one error in each wrong diagram, feedback physics right.
- Theory, summary, model answers and exit ticket agree; the conditions for depth independence, F_noste = G and the release equation are stated.
