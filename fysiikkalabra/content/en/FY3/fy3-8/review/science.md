VERDICT: PASS
CONTENT-HASH: dbae0fbab66f255d

## Blocking

## Polish
- inquiry.json:144 (`howto`) — "The changes are drawn exaggerated a hundred times" now follows the sentence that introduces the bond graph, but the factor applies only to the lattice and the rod; the bond graph has no scale — write "The changes in the lattice and the rod are drawn …".
- inquiry.json:144 (`howto`) — "potential energy of a bond" is a new term for an FY3 student (E_p is FY4) — add a few words, e.g. "the energy of the interaction between two particles".
- inquiry.json:241 (`johtopaatos` model) — "6.0 mm" stands next to "12.0 mm", while the pred-1 feedback says 6.00 mm — write 6.00 mm.

## Checked
- Numbers recomputed in one script, all agree: worked example 86.4 mm (at least 87 mm), 0.072 %; pred-1 and pred-2 6.00 and 12.0 mm, 0.0600 %; `olomuodot` 0.36, 2.1, 11, 34 cm³; `virhe` 27.9 and 1.84 mm (×15, 0.7 %); `siirto` 44 mm (43 mm with glass, ratio 41); check-2 23 from both columns; exit ticket 21 mm; mistake values 0.044, 110, 46, 15.3.
- Ran the simulation with the English strings at eight settings (three materials, −40 to 120 °C, 1–100 m): dT, dL and rel equal the formula, no page errors; exp-1 and exp-2 give the values the feedback quotes.
- Bond curve: the sim's time average equals the analytic Morse mean at every setting (0.207 at −40 °C, 0.272 at 20 °C, 0.394 at 120 °C); the outward swing is longer than the inward one, and the mean moves right as T rises, as `howto`, `model` and pred-3 say.
- New texts (pred-3 Bea, `howto`, `model`, exp-1) agree with the drawing: lattice symmetric, potential energy curve asymmetric, qualitative and the same for every substance.
- The English axis labels (potential energy, distance between particles, mean distance) name the right quantities.
- exp-1 locks material and L₀; exp-2 locks material and T: each isolates its varied parameter.
- Conditions stated: about 100 K for solids, near 20 °C for liquids, constant pressure for gases, γ ≈ 3α for small changes; largest real change in the sim 0.23 %.
- Every choice item has exactly one correct option and right feedback; water anomaly, hole and shrink fit have the right mechanism.
- The changed canvas-size assertion only follows the taller canvas; no physics assertion was loosened.
