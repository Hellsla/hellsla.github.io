VERDICT: PASS
CONTENT-HASH: 3c082046db1d37a4

## Blocking

## Polish
- inquiry.json:277, `exp-3` solution, Reasonableness — "The point of spring C is the highest on the graph", but the graph shows only the chosen spring's points, so A, B and C are never seen together — say that the point of C lies higher than those of A and B when the spring is changed.
- inquiry.json:334, `mittaus`; lesson.md:126, "The spring constant from a measurement" — "weight" names both the hung body and the force mg ("a force equal to its weight") — call the body a "mass" throughout, as the lesson's next sentence does.

## Checked
- English compared with the Finnish text: the same claims, conditions, signs, units and numbers in lesson.md, inquiry.json and the exit ticket (numbers also compared by script).
- Recomputed with own formulas: k = 392.4 N/m, E_p = 0.1766 J, spring C 80 N/m, siirto 3.354 m/s, check-2 +10 N, check-3 0.15 m and N = 59 N; every listed mistake value.
- `mittaus`: least-squares slope through the origin 29.95 N/m, read value 30 N/m.
- F = −kx: origin at the rest length, no overstretching; the hanging spring's restoring force includes the weight.
- E_p as the triangle's area under (x, F_v); four times at double the extension.
- Force diagrams: `esimerkki`, `pari` and `malli-laatikko` right in objects, directions and lengths; in `virhe` F_2 is the only error.
- `kulmakerroin`: coordinates give the slope 40 N/m; English labels name the right quantities.
- Simulation run in the English preview (B −0.10 and 0.05 m, C and A 0.10 m): F, F_k, F_v and E_p match the model and the feedback; English interface strings right.
- Experiments isolate x or the spring; the measured keys exist; each choice has one correct option.
- Hash the same at the start and the end.
