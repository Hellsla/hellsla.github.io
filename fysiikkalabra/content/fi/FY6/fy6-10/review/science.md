VERDICT: PASS
CONTENT-HASH: 49563a379965e6d2

## Blocking

## Polish
- lesson.md:159 — the grounding sentence says the conductor "jää varatuksi" without the order that makes it so (the ground is cut while the rod is still near, then the rod is taken away) or the sign (opposite to the rod's) — add "kun maadoitus katkaistaan ennen kuin sauva viedään pois; varaus on sauvan varaukselle vastakkaismerkkinen".
- inquiry.json johtopaatos.model — "Kun q2 muutettiin negatiiviseksi, voiman suuruus pysyi samana" holds only for the same |q2|; koe-2's intro leaves the negative value open — write "samansuuruiseksi negatiiviseksi (−20 nC)".
- lesson.md:335 — "kummankin varauksen kaksinkertaistaminen nelinkertaistaa" could be read as "either one" — write "molempien varausten" (carried over from earlier rounds).
- sim.js fieldLines — the line count `max(4, 2·round(|q|/5))` stops being proportional at ±5 nC (4 lines against 16 at 40 nC). The lesson never claims proportional density — drop the minimum, or correct the code comment.
- lesson-answers.py:811 — `vety-suhde` is computed, but no lesson text uses it — remove it.

## Checked
- Recomputed with my own formulas in one script: Q = ne (3,1·10¹¹; 6,24·10¹⁸), the graph's 4,0/1,0/0,44/0,25 mN, pysähdy 0,10 N, the example 2,397·10⁻⁴ N, 24 mg and 0,96 mN, Etsi virhe 5,6·10⁻⁸/5,6·10⁻⁴/1,1·10⁻⁷ N, siirto 0,923 mN (mistakes 0,0461 and 9,23·10⁻⁵ mN), tarkistus-2 30,0 nC (900, 3000), koe-1 ratio 16, koe-2 1,998 mN, and the exit ticket (n = 2, ratio 1). All agree with lesson-answers.py.
- The kuvaaja SVG is to scale: all 121 polyline points lie within 0,05 mN of F(r) for 20 nC charges. check-graph's points match 30 nC charges.
- The ennuste-1 option figures: rows at 3,0 and 6,0 cm, arrows 0,50/0,25/1,0/0,90 L. Only the 0,25 L figure is correct.
- sim.js: Coulomb's law with the right units; F12 = F21, equal and opposite; directions from the sign; arrows 30 px/mN with a break mark. The graph range covers the 16 mN maximum, and the 1/r² axis is in 1/cm². Field-line heads point along E.
- simState gives the measured keys (F, F12, F21). koe-1 locks q1 and q2 and varies r; koe-2 locks q1 and r and varies q2. Each setup isolates its parameter.
- The model limits are said: point charges, no induction (a neutral sphere feels no force in the sim), model values, and the caveat for spheres close together.
- Each prediction has exactly one correct option. The distractors' feedback is right, including the mechanisms in ennuste-3.
- Causality: a neutral body is attracted through induction or polarisation plus the force weakening with distance. Rubbing moves electrons, and charge is conserved.
- Figures: hankaus (−3e/+3e), influenssi, kentta and coulomb (F21 on q1, F12 on q2) agree with the text and with the sim's readout.
- Scope matches FY6: the point-charge field is only qualitative, I = Q : t is linked, and k is for vacuum with air said to be almost the same. The hash was the same at the start and the end.
