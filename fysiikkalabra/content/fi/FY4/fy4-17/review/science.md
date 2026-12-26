VERDICT: PASS
CONTENT-HASH: 9432e3671a77c4e4

## Blocking

## Polish
- inquiry.json `siirto` — 282 kg assumes that the load itself displaces no water — say that the load stays above the surface.
- exit-ticket.json (Ilmapallo leijuu) — "pallon paino" should include the gas inside, as the theory says ("pallon ja heliumin paino yhteensä") — write "pallon ja sen sisällä olevan kaasun paino".
- lesson.md (Esimerkki, task text) — h = V_syrj/L² holds only when the cube floats with its bottom face horizontal — say so in the task.
- lesson.md (hero figure) — about a fifth of the drawn iceberg's area is above the surface, while the exit ticket says about 10 % — make the tip smaller.
- inquiry.json `simulaatio` `calc` — in F_noste + F_v − G = ma the F_v is signed (negative when the cube rises), but the readout shows its magnitude — add "F_v on negatiivinen, kun kuutio nousee".

## Checked
- Hash the same at the start and the end.
- Sim code change (arrow scale) read in full: the scaling is increasing, so a larger force never gets a shorter arrow, and held or settled arrows add up.
- Sim run in the browser at 1280 px, held: 5 materials × 3 liquids × 3 volumes × 5 depths (225 states); G, F_noste and F_p agree with my own formulas in all.
- Sim run, released: 5 × 3 × 3 × 2 depths (90 runs); all settle, and F_noste, N and the submerged share agree; ΣF equals the sum of the forces during motion; largest speed 3,9 m/s, under the arrow scale's 4,5 m/s.
- Sim force diagrams seen for six cases (pine and steel, water and mercury, held and free): directions, application points, lengths and break marks right; the howto states when lengths may be compared.
- Experiments 1–4: each setup isolates its varied parameter, and the values quoted are the sim's.
- Recomputed: worked example 0,640 and 6,40 cm, `siirto` 282 kg, `check-2` 320 cm³, `check-3` 2,65 / 0,981 / 1,67 N, person in air 0,89 N, iceberg 0,90, steel in mercury 57,6 %.
- Predictions, questions and checks: exactly one correct option, distractors wrong, feedback physics right; `check-1` b–d have one error each.
- Figures `noste`, `ydin`, `kaava`, `esimerkki`, `esimerkki-tulos`: lengths and shares to scale, forces agree with the motion.
- Theory, summary, model answers and exit ticket agree; conditions for depth independence, F_noste = G and the release equation are stated.
